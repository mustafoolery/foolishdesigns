#!/usr/bin/env python3
"""foolishdesigns palettes. Standard library only.

Generate:  python3 palette.py generate [--seed "#e30613"] [--mood warm|cool|muted|vivid|earthy|pastel] [--dark]
Read:      python3 palette.py from https://coolors.co/264653-2a9d8f-e9c46a-f4a261-e76f51 [--dark]
           python3 palette.py from "#264653 #2a9d8f #e9c46a" [--dark]
Test:      python3 palette.py --selftest

Prints the swatches, a Coolors link to open and tweak them, role assignments (bg, fg, accent...)
with contrast ratios, and a :root block. `generate` uses Colormind's UI model when it is reachable
and a local harmony generator otherwise. Coolors itself has no public API, so its links are read and written, not fetched.
"""
import colorsys
import json
import os
import random
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check import contrast, lum  # noqa: E402

MOODS = {  # (saturation range, lightness range, hue centre or None)
    "warm": ((0.55, 0.85), (0.35, 0.65), 25), "cool": ((0.45, 0.8), (0.3, 0.6), 210),
    "muted": ((0.15, 0.35), (0.3, 0.6), None), "vivid": ((0.8, 1.0), (0.45, 0.6), None),
    "earthy": ((0.25, 0.5), (0.25, 0.55), 35), "pastel": ((0.5, 0.8), (0.75, 0.88), None),
}


def hx(rgb):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(c))) for c in rgb)


def rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def sat(h):
    return colorsys.rgb_to_hls(*[c / 255 for c in rgb(h)])[2]


def parse(text):
    found = re.findall(r"(?<![0-9a-fA-F])([0-9a-fA-F]{6})(?![0-9a-fA-F])", text)
    return ["#" + f.lower() for f in found]


def local(seed, mood, rnd):
    (s0, s1), (l0, l1), centre = MOODS.get(mood or "", ((0.45, 0.85), (0.35, 0.6), None))
    if seed:
        h, _, _ = colorsys.rgb_to_hls(*[c / 255 for c in rgb(seed)])
    else:
        h = ((centre + rnd.uniform(-25, 25)) % 360) / 360 if centre is not None else rnd.random()
    offsets = rnd.choice([(0, 0.08, -0.08, 0.5, 0.5), (0, 0.33, 0.67, 0.04, 0.5), (0, 0.42, 0.58, 0.08, 0.0)])
    cols = [hx([c * 255 for c in colorsys.hls_to_rgb((h + o) % 1, rnd.uniform(l0, l1), rnd.uniform(s0, s1))])
            for o in offsets[:3]]
    cols.append(hx([c * 255 for c in colorsys.hls_to_rgb(h, 0.95, 0.25)]))  # tinted light neutral
    cols.append(hx([c * 255 for c in colorsys.hls_to_rgb(h, 0.1, 0.3)]))    # tinted dark neutral
    return ([seed] + cols[1:]) if seed else cols


def generate(seed, mood, rnd):
    try:
        body = {"model": "ui", "input": [rgb(seed) if seed else "N", "N", "N", "N", "N"]}
        # Colormind only serves plain http; the request carries colours only, nothing about the user
        d = json.loads(urllib.request.urlopen(urllib.request.Request(
            "http://colormind.io/api/", data=json.dumps(body).encode(),
            headers={"User-Agent": "foolishdesigns-skill/1.0"}), timeout=8).read())
        return [hx(c) for c in d["result"]], "colormind"
    except Exception:
        return local(seed, mood, rnd), "local"


def roles(cols, dark):
    by_l = sorted(cols, key=lum)
    bg = by_l[0] if dark else by_l[-1]
    # nudge the background toward a usable surface if the palette has none
    if dark and lum(bg) > 0.03:
        bg = hx([c * 0.25 for c in rgb(bg)])
    if not dark and lum(bg) < 0.8:
        bg = hx([c + (255 - c) * 0.88 for c in rgb(bg)])
    rest = [c for c in cols if c != bg]
    fg = max(rest, key=lambda c: contrast(c, bg))
    if contrast(fg, bg) < 7:  # build a tinted near-black / near-white text colour
        fg = hx([c * 0.12 for c in rgb(fg)]) if not dark else hx([c + (255 - c) * 0.9 for c in rgb(fg)])
    others = sorted([c for c in rest if c != fg], key=sat, reverse=True)
    out = {"bg": bg, "fg": fg}
    for name, c in zip(["accent", "accent-2", "surface"], others):
        out[name] = c
    return out


def report(cols, dark, source):
    print("palette:", " ".join(cols), f"({source})")
    print("coolors:", "https://coolors.co/" + "-".join(c.lstrip("#") for c in cols))
    r = roles(cols, dark)
    print("\nroles (contrast vs bg):")
    for k, v in r.items():
        if k == "bg":
            print(f"  --{k:9} {v}")
            continue
        c = contrast(v, r["bg"])
        use_ = "any text" if c >= 4.5 else "large text / UI edges" if c >= 3 else "fills only, put --fg text on it"
        on = "#000" if contrast("#000000", v) >= contrast("#ffffff", v) else "#fff"
        print(f"  --{k:9} {v}  {int(c * 100) / 100:5.2f}:1  {use_}; text on it: {on}")  # floor, so 4.499 never shows as 4.50
    print("\n:root {")
    for k, v in r.items():
        print(f"  --{k}: {v};")
    print("}")
    return r


def selftest():
    assert parse("https://coolors.co/264653-2a9d8f-e9c46a") == ["#264653", "#2a9d8f", "#e9c46a"]
    rnd = random.Random(1)
    for mood in list(MOODS) + [None]:
        for dark in (False, True):
            cols = local(None, mood, rnd)
            assert len(cols) == 5 and all(re.fullmatch(r"#[0-9a-f]{6}", c) for c in cols)
            r = roles(cols, dark)
            assert contrast(r["fg"], r["bg"]) >= 7, (mood, dark, r)
    assert local("#e30613", "warm", rnd)[0] == "#e30613"
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        selftest()
        sys.exit(0)
    if not a or a[0] not in ("generate", "from"):
        sys.exit(__doc__)
    dark = "--dark" in a
    if a[0] == "from":
        cols = parse(" ".join(x for x in a[1:] if not x.startswith("--")))
        if len(set(cols)) < 2:
            sys.exit("need at least 2 different hex colours or a coolors.co palette link")
        report(cols, dark, "given")
    else:
        seed = a[a.index("--seed") + 1].lower() if "--seed" in a else None
        if seed and not re.fullmatch(r"#?[0-9a-f]{6}", seed):
            sys.exit("--seed must be a 6-digit hex colour")
        seed = ("#" + seed.lstrip("#")) if seed else None
        mood = a[a.index("--mood") + 1] if "--mood" in a else None
        cols, source = generate(seed, mood, random.Random())
        report(cols, dark, source)
