#!/usr/bin/env python3
"""foolishdesigns stock images. Standard library only.

Search:  python3 images.py search "artisan bread bakery" [--n 8] [--orientation landscape|portrait|squarish] [--preview DIR]
         --preview saves small thumbnails to DIR so you can look at them before choosing.
Use:     python3 images.py use <id> [<id> ...] [--out assets]   (ids from a search, e.g. unsplash:abc123)
Test:    python3 images.py --selftest

No API key needed. By default it searches Openverse's curated free-stock libraries (StockSnap,
WordPress Photo Directory, Rawpixel, Nappy, WOCinTech: photographs, mostly CC0), then all of Openverse
if that finds too little. Optional upgrades if a key happens to be set: Unsplash (UNSPLASH_ACCESS_KEY),
Pexels (PEXELS_API_KEY). Force one with --provider unsplash|pexels|stock|openverse.
`use` follows each provider's rules: Unsplash photos are hotlinked and the download is
registered with Unsplash (their API terms); Pexels and Openverse photos are downloaded to --out.
Every `use` appends the required credit to <out>/CREDITS.md and prints an HTML credit line.
"""
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request

UA = "foolishdesigns-skill/1.0"
UTM = "utm_source=foolishdesigns&utm_medium=referral"
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "foolishdesigns", "last_search.json")
STOCK_SOURCES = "stocksnap,wordpress,rawpixel,nappy,woc_tech"
ORIENT = {"pexels": {"squarish": "square"}, "openverse": {"landscape": "wide", "portrait": "tall", "squarish": "square"}}


def is_web(url):
    return str(url).lower().startswith(("https://", "http://"))


def link(url, text):
    """Titles, names and URLs come from strangers' uploads and end up in the user's page: escape them all."""
    text = html.escape(str(text))
    return f'<a href="{html.escape(url)}">{text}</a>' if is_web(url) else text


def get(url, headers=None, data=None):
    if not is_web(url):  # urllib would happily read file:// paths named by a search result
        raise ValueError(f"not a web address: {url}")
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def norm_unsplash(p):
    name, prof = p["user"]["name"], p["user"]["links"]["html"]
    return {"id": "unsplash:" + p["id"], "provider": "unsplash",
            "url": p["urls"]["raw"] + "&w=2000&q=80&fm=jpg&fit=max",
            "thumb": p["urls"]["small"], "width": p["width"], "height": p["height"],
            "alt": p.get("alt_description") or p.get("description") or "",
            "page": p["links"]["html"], "track": p["links"]["download_location"],
            "credit_html": f'Photo by {link(f"{prof}?{UTM}", name)} on {link(f"https://unsplash.com/?{UTM}", "Unsplash")}',
            "credit_text": f"Photo by {name} on Unsplash ({p['links']['html']})", "license": "Unsplash License"}


def norm_pexels(p):
    return {"id": "pexels:%s" % p["id"], "provider": "pexels", "url": p["src"]["large2x"],
            "thumb": p["src"]["medium"], "width": p["width"], "height": p["height"], "alt": p.get("alt") or "",
            "page": p["url"], "track": None,
            "credit_html": f'Photo by {link(p["photographer_url"], p["photographer"])} on {link("https://www.pexels.com", "Pexels")}',
            "credit_text": f"Photo by {p['photographer']} on Pexels ({p['url']})", "license": "Pexels License"}


def norm_openverse(p):
    lic_code = (p.get("license") or "").lower()
    ver = p.get("license_version") or ""
    lic = {"cc0": f"CC0 {ver}".strip(), "pdm": "Public Domain Mark"}.get(lic_code, f"CC {lic_code.upper()} {ver}".strip())
    source = (p.get("source") or p.get("provider") or "openverse").replace("_", " ").title()
    who = f"by {p['creator']}" if p.get("creator") else f"via {source}"
    title = p.get("title") or "Photo"
    return {"id": "openverse:" + p["id"], "provider": "openverse", "source": source, "url": p["url"],
            "thumb": p.get("thumbnail") or p["url"], "width": p.get("width"), "height": p.get("height"),
            "alt": p.get("title") or "", "page": p.get("foreign_landing_url"), "track": None,
            "credit_html": f'{link(p.get("foreign_landing_url"), title)} {html.escape(who)}, {link(p.get("license_url"), lic)}',
            "credit_text": p.get("attribution") or f'"{title}" {who} ({lic})', "license": lic}


def search(query, n, orientation, provider):
    q = urllib.parse.quote(query)
    order = [provider] if provider else ["unsplash", "pexels", "stock", "openverse"]
    found = []
    for prov in order:
        try:
            if prov == "unsplash" and os.environ.get("UNSPLASH_ACCESS_KEY"):
                o = f"&orientation={orientation}" if orientation else ""
                d = json.loads(get(f"https://api.unsplash.com/search/photos?query={q}&per_page={n}&content_filter=high{o}",
                                   {"Authorization": "Client-ID " + os.environ["UNSPLASH_ACCESS_KEY"], "Accept-Version": "v1"}))
                return [norm_unsplash(p) for p in d["results"]]
            if prov == "pexels" and os.environ.get("PEXELS_API_KEY"):
                o = f"&orientation={ORIENT['pexels'].get(orientation, orientation)}" if orientation else ""
                d = json.loads(get(f"https://api.pexels.com/v1/search?query={q}&per_page={n}{o}",
                                   {"Authorization": os.environ["PEXELS_API_KEY"]}))
                return [norm_pexels(p) for p in d["photos"]]
            if prov in ("stock", "openverse"):
                o = f"&aspect_ratio={ORIENT['openverse'][orientation]}" if orientation else ""
                src = f"&source={STOCK_SOURCES}" if prov == "stock" else "&size=large"
                # commercial + modification: excludes NC and ND licences, so results are safe for client work
                d = json.loads(get(f"https://api.openverse.org/v1/images/?q={q}&page_size={n}&category=photograph"
                                   f"&license_type=commercial,modification{src}{o}"))
                seen = {r["id"] for r in found}
                found += [r for r in map(norm_openverse, d["results"]) if r["id"] not in seen]
                if len(found) >= min(n, 4) or provider:  # enough curated stock: don't dilute it with general results
                    return found[:n]
                continue
        except Exception as e:  # provider down or key rejected: fall through to the next one
            print(f"note: {prov} failed ({e}); trying next provider", file=sys.stderr)
    return found[:n]


def pixel_size(data):
    """Width, height of a JPEG/PNG/WebP from its bytes (listed sizes are often the original, not what is served)."""
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        if data[12:16] == b"VP8 ":
            return int.from_bytes(data[26:28], "little") & 0x3FFF, int.from_bytes(data[28:30], "little") & 0x3FFF
        if data[12:16] == b"VP8L":
            b = int.from_bytes(data[21:25], "little")
            return (b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1
        if data[12:16] == b"VP8X":
            return int.from_bytes(data[24:27], "little") + 1, int.from_bytes(data[27:30], "little") + 1
    i = 2
    while data[:2] == b"\xff\xd8" and i + 9 < len(data):
        if data[i] != 0xFF:
            break
        marker, seg = data[i + 1], int.from_bytes(data[i + 2:i + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
        i += 2 + seg
    return None, None


def use(ids, out):
    cached = {r["id"]: r for r in json.load(open(CACHE))} if os.path.exists(CACHE) else {}
    os.makedirs(out, exist_ok=True)
    for i in ids:
        r = cached.get(i)
        if not r:
            sys.exit(f"unknown id {i}: run search first (results are cached in {CACHE})")
        if r["provider"] == "unsplash":
            get(r["track"], {"Authorization": "Client-ID " + os.environ.get("UNSPLASH_ACCESS_KEY", "")})
            src = r["url"]  # Unsplash API terms: hotlink, don't rehost
        else:
            ext = (re.search(r"\.(jpe?g|png|webp)(?:$|\?)", r["url"], re.I) or [None, "jpg"])[1].lower()
            src = os.path.join(out, re.sub(r"[^\w-]", "-", i) + "." + ext)
            data = get(r["url"])
            with open(src, "wb") as f:
                f.write(data)
            w, h = pixel_size(data)
            if w:
                r = {**r, "width": w, "height": h}
            else:
                print(f"note: {i} may not be an image; open {src} before using it", file=sys.stderr)
            if w and w < 1600:
                print(f"note: {i} is {w}px wide: fine for cards and half-width slots, too soft for a full-width hero", file=sys.stderr)
        with open(os.path.join(out, "CREDITS.md"), "a", encoding="utf-8") as f:
            f.write(f"- {r['credit_text']} | {r['license']}\n")
        print(json.dumps({"id": i, "src": src, "width": r["width"], "height": r["height"],
                          "alt": r["alt"], "credit_html": r["credit_html"]}))


def selftest():
    u = norm_unsplash({"id": "x1", "width": 4000, "height": 3000, "alt_description": "bread on a table",
                       "urls": {"raw": "https://images.unsplash.com/p?ixid=1", "small": "s"},
                       "links": {"html": "https://unsplash.com/photos/x1", "download_location": "https://api.unsplash.com/photos/x1/download"},
                       "user": {"name": "Ana", "links": {"html": "https://unsplash.com/@ana"}}})
    assert u["url"].endswith("&w=2000&q=80&fm=jpg&fit=max") and "utm_source" in u["credit_html"] and u["track"]
    p = norm_pexels({"id": 7, "width": 10, "height": 10, "alt": "a", "url": "https://pexels.com/p/7",
                     "photographer": "Bo", "photographer_url": "https://pexels.com/@bo",
                     "src": {"large2x": "L", "medium": "M"}})
    assert p["id"] == "pexels:7" and "Pexels" in p["credit_html"]
    o = norm_openverse({"id": "z", "url": "https://x/y.jpg", "license": "by", "license_version": "4.0",
                        "license_url": "https://cc/by/4.0", "title": "T", "creator": "C", "foreign_landing_url": "https://f"})
    assert o["license"] == "CC BY 4.0" and "C" in o["credit_text"]
    z = norm_openverse({"id": "q", "url": "u", "license": "cc0", "license_version": "1.0", "source": "rawpixel"})
    assert z["license"] == "CC0 1.0" and "via Rawpixel" in z["credit_html"], z
    png = b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0dIHDR" + (640).to_bytes(4, "big") + (480).to_bytes(4, "big")
    assert pixel_size(png) == (640, 480)
    jpg = b"\xff\xd8" + b"\xff\xe0\x00\x04ab" + b"\xff\xc0\x00\x11\x08" + (300).to_bytes(2, "big") + (960).to_bytes(2, "big") + b"\x03" + b"\x00" * 12
    assert pixel_size(jpg) == (960, 300)
    bad = norm_openverse({"id": "b", "url": "u", "license": "by", "title": "<img onerror=x>", "creator": "<script>",
                          "foreign_landing_url": "javascript:alert(1)"})["credit_html"]
    assert "<" not in bad and "javascript:" not in bad and "None" not in bad, bad
    try:
        get("file:///etc/hostname")
        raise AssertionError("file:// was read")
    except ValueError:
        pass
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        selftest()
        sys.exit(0)
    if len(a) < 2 or a[0] not in ("search", "use"):
        sys.exit(__doc__)

    def opt(name, default=None):
        return a[a.index(name) + 1] if name in a else default
    rest = [x for j, x in enumerate(a[1:], 1) if not x.startswith("--") and not a[j - 1].startswith("--")]
    if a[0] == "search":
        res = search(" ".join(rest), int(opt("--n", 8)), opt("--orientation"), opt("--provider"))
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        prev = json.load(open(CACHE)) if os.path.exists(CACHE) else []
        json.dump((res + prev)[:200], open(CACHE, "w"))
        prev_dir = opt("--preview")
        for r in res:
            if prev_dir:
                os.makedirs(prev_dir, exist_ok=True)
                data = None
                for src in (r["thumb"], r["url"]):  # Openverse's thumbnail proxy sometimes fails; the full image still works
                    try:
                        data = get(src)
                        break
                    except Exception:
                        pass
                if data:
                    with open(os.path.join(prev_dir, re.sub(r"[^\w-]", "-", r["id"]) + ".jpg"), "wb") as f:
                        f.write(data)
                else:
                    print(f"note: no preview for {r['id']}", file=sys.stderr)
            print(json.dumps({k: r.get(k) for k in ("id", "source", "width", "height", "alt", "thumb", "page", "license")}))  # width/height: listed size; `use` reports the real one
        if not res:
            print("no results: try a broader query, or use style-appropriate CSS/SVG art instead of photos")
    else:
        use(rest, opt("--out", "assets"))
