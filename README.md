# foolishdesigns

A Claude skill that designs and builds **websites, posters, app screens, dashboards, social graphics and UI components** in a named design style, for any industry. It runs the whole workflow by itself: it finds inspiration, builds a colour palette, picks stock photos, plans the layout, builds the design and checks its own work. **No API keys needed.**

```
/poster bauhaus jazz night at the Blue Room, march 14
/website cyberpunk mobile dog grooming van in Portland
"make me a swiss-style poster for my friend's bake sale"
```

<img src="examples/rohbau-festival-poster/rohbau-poster-v3.png" alt="Brutalist poster for the Rohbau music festival" width="600">

| ![swiss poster](examples/swiss-bake-sale-poster/bake-sale-poster.png) | ![brutalist poster](examples/brutalist-zine-poster/poster.png) | ![minimal poster](examples/minimal-open-mic-poster/open-mic-poster.png) |
|---|---|---|

![bauhaus coffee site](examples/bauhaus-coffee-site/desktop.png)

More in [`examples/`](examples/): all but the Rohbau poster came from a single prompt.

## Styles (12)

brutalist · swiss · editorial · neo-brutalist · minimal · glass · retro-terminal · y2k · bauhaus · art-deco · memphis · cyberpunk

Each style file sets out its philosophy, what it must and must not do, design tokens, layout patterns, search queries for inspiration, and accessibility traps. Mix two styles with `+` (`brutalist+y2k`), or say `random`.

## Formats (6)

`website` · `poster` · `app` · `dashboard` · `social` · `component`, each with its own rules for planning, building and deciding when it's done.

## What it does

1. **Parses** the request: format, style, brief and industry, from a command or plain English.
2. **Researches** 3–5 real examples online and notes what to borrow. It never copies.
3. **Colours:** uses your brand colours or a Coolors link, the style's own palette, or a generated one (Colormind, or a built-in generator if that's down). You always get a Coolors link to tweak it.
4. **Photos:** free stock photos, mostly CC0 (StockSnap, the WordPress Photo Directory, Rawpixel, Nappy and WOCinTech, via [Openverse](https://openverse.org)). Credits are added automatically. Unsplash and Pexels are used only if you happen to have a key set.
5. **Composes:** picks the composition that fits the brief (rule of thirds, golden ratio, golden spiral, diagonal, symmetry, radial, modular grid, Z/F-pattern and more) and follows shared rules for spacing, layout, type and colour.
6. **Plans** the layout and tokens using the style's rules and an industry guide (20 industries plus a fallback, with compliance flags: no invented reviews, prices or claims).
7. **Builds** in your project's stack, as a single HTML file, a claude.ai artifact, or in Figma/Framer when those are connected.
8. **Checks itself:** `scripts/check.py` checks weekday/date mismatches, overused fonts, contrast, focus styles, reduced motion, alt text, page titles, image credits and leftover placeholders. It then renders the design in headless Chromium, looks at it, and fixes what it sees.

## Install

**Claude Code**
```bash
git clone https://github.com/mustafoolery/foolishdesigns.git
mkdir -p ~/.claude/skills ~/.claude/commands
ln -s "$PWD/foolishdesigns/skills/foolishdesigns" ~/.claude/skills/foolishdesigns
ln -s "$PWD"/foolishdesigns/commands/*.md ~/.claude/commands/   # optional: /website, /poster, /app ...
```
Then type `/foolishdesigns`, `/poster`, `/website` and so on, or just ask for "a memphis-style flyer for…".

**claude.ai / Claude Design:** download `foolishdesigns.zip` from the [latest release](https://github.com/mustafoolery/foolishdesigns/releases/latest) (or zip `skills/foolishdesigns` yourself, with the folder at the zip root), then go to **Customize → Skills → Add → Upload skill**. On claude.ai there are no slash commands, so just ask in plain words ("poster", "website" and so on).

**Optional:** Python 3 (for the scripts) and a headless Chromium (e.g. `npx playwright install chromium-headless-shell`) so the skill can render and look at its work.

## Add a style or format

Copy any file in `skills/foolishdesigns/styles/` or `formats/`, keep the headings, and save it under a new name. Nothing else changes.

## Tests

```bash
python3 skills/foolishdesigns/scripts/check.py --selftest
python3 skills/foolishdesigns/scripts/palette.py --selftest
python3 skills/foolishdesigns/scripts/images.py --selftest
```

## License

MIT. The stock photos in `examples/bauhaus-coffee-site/assets/` are CC0; see their `CREDITS.md`.
