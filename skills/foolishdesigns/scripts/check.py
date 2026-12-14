#!/usr/bin/env python3
"""foolishdesigns self-check: python3 check.py page.html [style.css ...] | --selftest
Prints FAIL/WARN lines. Exit 1 if any FAIL. Standard library only."""
import datetime
import os
import re
import sys
import tempfile

OVERUSED_FONTS = {"inter", "roboto", "open sans", "poppins", "montserrat", "lato",
                  "arial", "helvetica", "helvetica neue", "system-ui", "sans-serif", "serif"}
GENERIC = {"sans-serif", "serif", "monospace", "system-ui", "ui-monospace", "cursive",
           "inherit", "initial", "unset", "revert"}


def lum(hex_):
    h = hex_.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    hi, lo = sorted([lum(a), lum(b)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


WEEKDAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
_WD = r"(monday|mon|tuesday|tues|tue|wednesday|wed|thursday|thurs|thu|friday|fri|saturday|sat|sunday|sun)\.?"
_MO = r"(january|jan|february|feb|march|mar|april|apr|may|june|jun|july|jul|august|aug|september|sept|sep|october|oct|november|nov|december|dec)\.?"
_DAY = r"(\d{1,2})(?:st|nd|rd|th)?"
_YR = r"(?:,?\s+(\d{4}))?"
DATE_RES = [  # "Sunday 19 December 2026" and "Friday, Dec 19th, 2026"
    (re.compile(rf"\b{_WD},?\s+{_DAY}\s+{_MO}\b{_YR}", re.I), (1, 2, 3, 4)),
    (re.compile(rf"\b{_WD},?\s+{_MO}\s+{_DAY}\b{_YR}", re.I), (1, 3, 2, 4)),
]
# shortcut: English day/month names only, no numeric dates like 19/12; add patterns if other languages are needed


def date_issues(text, today=None):
    """Weekday names that don't match their date. Explicit year: FAIL. No year: the next such date from today: WARN."""
    today = today or datetime.date.today()
    fails, warns = [], []
    for rx, (iw, idy, imo, iyr) in DATE_RES:
        for m in rx.finditer(text):
            wd = WEEKDAYS.index(m.group(iw).lower()[:3])
            day, mon = int(m.group(idy)), MONTHS.index(m.group(imo).lower()[:3]) + 1
            year = int(m.group(iyr)) if m.group(iyr) else None
            try:
                d = datetime.date(year or today.year, mon, day)
                if not year and d < today:
                    d = d.replace(year=today.year + 1)
            except ValueError:
                (fails if year else warns).append(f"'{m.group(0)}' is not a real date")
                continue
            if d.weekday() != wd:
                real = d.strftime("%A")
                msg = f"'{m.group(0)}': {d:%d %b %Y} is a {real}" + ("" if year else " (no year given; assumed the next one)")
                (fails if year else warns).append(msg + ". Drop the weekday or fix the date, and ask the user which is right")
    return fails, warns


def check(html, css):
    fails, warns = [], []
    # shortcut: regex CSS parsing; nested @media blocks and external stylesheets over the network are not followed
    css = css + "\n" + "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S | re.I))
    css_nc = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css_nc = re.sub(r"\s*\}", ";}", css_nc)  # the last declaration in a block may omit its ';'
    tokens = dict(re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", css_nc))

    def resolve(v, depth=0):
        m = re.search(r"var\((--[\w-]+)", v)
        return resolve(tokens.get(m.group(1), v), depth + 1) if m and depth < 5 else v.strip()

    # fonts: flag overused first-choice families
    for decl in re.findall(r"(?:font-family|--font[\w-]*)\s*:\s*([^;]+);", css_nc):
        first = resolve(decl).split(",")[0].strip().strip("'\"").lower()
        if first in OVERUSED_FONTS:
            warns.append(f"overused font first in stack: '{first}' (swap it, or keep only if the style requires raw/system type)")
    families = {resolve(d).split(",")[0].strip().strip("'\"").lower()
                for d in re.findall(r"font-family\s*:\s*([^;]+);", css_nc)}
    families -= GENERIC
    if len(families) > 2:
        warns.append(f"{len(families)} font families in use ({', '.join(sorted(families))}); styles allow 2 unless stated")

    # contrast: any rule block that sets both color and background
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css_nc):
        fg = re.search(r"(?<![-\w])color\s*:\s*([^;]+);", body)
        bg = re.search(r"background(?:-color)?\s*:\s*([^;]+);", body)
        if fg and bg:
            f, b = resolve(fg.group(1)), resolve(bg.group(1))
            if re.fullmatch(r"#[0-9a-fA-F]{3,6}", f) and re.fullmatch(r"#[0-9a-fA-F]{3,6}", b):
                r = contrast(f, b)
                if r < 3:
                    fails.append(f"contrast {r:.2f}:1 in '{sel.strip()[:40]}' ({f} on {b}): fails even for large text")
                elif r < 4.5:
                    warns.append(f"contrast {r:.2f}:1 in '{sel.strip()[:40]}' ({f} on {b}): large/bold text only")

    # hardcoded colours outside custom-property declarations
    no_tokens = re.sub(r"--[\w-]+\s*:[^;]+;", "", css_nc)
    blocks = " ; ".join(re.findall(r"\{([^{}]*)\}", no_tokens))  # declarations only, so #id selectors don't count
    hard = re.findall(r":[^;]*?(#[0-9a-fA-F]{3,8})\b", blocks)
    if hard:
        warns.append(f"{len(hard)} colour(s) hardcoded outside tokens, e.g. {hard[0]}")

    # motion, focus, alt, lang
    if re.search(r"\b(animation|transition)\s*:", css_nc) and "prefers-reduced-motion" not in css_nc:
        fails.append("animation/transition without a prefers-reduced-motion rule")
    if re.search(r"<(a|button|input|select|textarea)\b", html, re.I) and ":focus" not in css_nc:
        fails.append("interactive elements but no :focus-visible style")
    for img in re.findall(r"<img\b[^>]*>", html, re.I):
        if not re.search(r"\balt\s*=", img, re.I):
            fails.append(f"<img> without alt: {img[:60]}")
    if re.search(r"<html\b", html, re.I) and not re.search(r"<html\b[^>]*\blang=", html, re.I):
        fails.append("<html> has no lang attribute")

    # dates: weekday must match the date
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)))
    df, dw = date_issues(text)
    fails += df
    warns += dw

    # ship-ready
    if re.search(r"<html\b", html, re.I):
        if not re.search(r"<!--\s*composition:\s*\S", html, re.I):
            warns.append("no composition recorded: choose one from reference/composition.md and add "
                         "<!-- composition: <name>; runner-up <name>; focal x%,y% -->")
        if not re.search(r"<title>\s*\S", html, re.I):
            fails.append("no <title>")
        if not re.search(r"<meta[^>]+name=[\"']?viewport", html, re.I):
            warns.append("no <meta name=viewport> (needed for anything viewed on phones)")
    for img in re.findall(r"<img\b[^>]*>", html, re.I):
        if not (re.search(r"\bwidth\s*=", img, re.I) and re.search(r"\bheight\s*=", img, re.I)):
            warns.append(f"<img> without width/height (layout shift): {img[:60]}")
    if re.search(r"images\.unsplash\.com|assets/(pexels|openverse)-", html) and not re.search(
            r"Photo by|CC BY|CC0|Unsplash|Pexels|licensed under", re.sub(r"<img\b[^>]*>", "", html), re.I):
        fails.append("stock photos used but no visible credit (see reference/assets.md)")
    if re.search(r"lorem ipsum", html, re.I):
        fails.append("lorem ipsum left in the page")
    holders = re.findall(r"\[[a-z][^\]\n<>]{2,60}\]", re.sub(r"<[^>]+>", " ", html))
    if holders:
        warns.append(f"{len(holders)} placeholder(s) to fill before shipping, e.g. {holders[0]}")
    return list(dict.fromkeys(fails)), list(dict.fromkeys(warns))


def run(paths):
    """Each page is checked on its own, so one good page can't hide another's missing title or lang."""
    read = lambda p: open(p, encoding="utf-8").read()
    css = "".join(read(p) for p in paths if p.endswith(".css"))
    pages = [p for p in paths if not p.endswith(".css")]
    fails, warns = [], []
    for p in pages or [None]:
        f, w = check(read(p) if p else "", css)
        tag = f"{p}: " if len(pages) > 1 else ""
        fails += [tag + x for x in f]
        warns += [tag + x for x in w]
    return fails, warns


def selftest():
    bad = """<html><style>:root{--bg:#ffffff;--fg:#ffff00;--font:"Inter",sans-serif}
    .x{color:var(--fg);background:var(--bg);font-family:var(--font);transition:all .2s}
    .y{border:1px solid #123456}</style><a href=#>x</a><img src=a.png></html>"""
    f, w = check(bad, "")
    assert any("contrast" in x for x in f), f
    assert any("reduced-motion" in x for x in f), f
    assert any("focus" in x for x in f), f
    assert any("alt" in x for x in f), f
    assert any("lang" in x for x in f), f
    assert any("inter" in x for x in w), w
    assert any("hardcoded" in x for x in w), w
    assert any("title" in x for x in f), f
    assert any("width/height" in x for x in w), w
    f, w = check('<p>lorem ipsum [venue]</p><img src="https://images.unsplash.com/p" alt="" width=1 height=1>', "")
    assert any("lorem" in x for x in f) and any("credit" in x for x in f) and any("placeholder" in x for x in w), (f, w)
    good = """<html lang=en><!-- composition: thirds --><title>t</title><meta name="viewport" content="width=device-width"><style>:root{--bg:#ffffff;--fg:#111111;--font:"Fraunces",serif}
    .x{color:var(--fg);background:var(--bg);font-family:var(--font);transition:color .2s}
    a:focus-visible{outline:2px solid var(--fg)}
    @media (prefers-reduced-motion: reduce){.x{transition:none}}</style><a href=#>x</a><img src=a.png alt="" width=10 height=10></html>"""
    f, w = check(good, "")
    assert not f and not w, (f, w)
    t = datetime.date(2026, 12, 13)
    f, w = date_issues("Sunday 19 December 2026", t)
    assert f and "Saturday" in f[0], f
    assert date_issues("Saturday 19 December 2026", t) == ([], [])
    assert date_issues("Friday, Dec 19th, 2026 at 8pm", t)[0]
    assert date_issues("Sat, December 19th 2026", t) == ([], [])
    f, w = date_issues("Saturday 20 Dec", t)
    assert not f and w and "Sunday" in w[0], w
    assert date_issues("Thursday, January 8", t)[1]  # next Jan 8 is 2027, a Friday
    assert date_issues("JAN 08 2027, doors 7pm, Monitor sun 30 feb", t)[1]  # Feb 30 isn't real
    assert date_issues("Monday tasks, 7 sunny days", t) == ([], [])
    f, _ = check("<html lang=en><title>t</title><p>Sunday</p><p>19 December 2026</p></html>", "")
    assert any("Saturday" in x for x in f), f
    assert any("composition" in x for x in check("<html lang=en><title>t</title></html>", "")[1])
    assert check('<style>a{font-family:"Jost"}b{font-family:"Outfit"}c{font-family:inherit}.a:hover #add{margin:0}</style>', "") == ([], [])
    with tempfile.TemporaryDirectory() as d:
        for name, body in (("a.html", good), ("b.html", "<html></html>")):
            with open(os.path.join(d, name), "w") as fh:
                fh.write(body)
        f, _ = run([os.path.join(d, "a.html"), os.path.join(d, "b.html")])
        assert any("b.html: <html> has no lang" in x for x in f), f
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
        sys.exit(0)
    if not sys.argv[1:]:
        sys.exit(__doc__)
    fails, warns = run(sys.argv[1:])
    for x in fails:
        print("FAIL", x)
    for x in warns:
        print("WARN", x)
    if not fails and not warns:
        print("OK no issues found (still render and look at it)")
    sys.exit(1 if fails else 0)
