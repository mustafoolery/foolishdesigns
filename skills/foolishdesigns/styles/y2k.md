# Y2K

> Millennium optimism: chrome, iridescence, bubbly type, sparkles, the future as imagined in 1999.

## Philosophy
Y2K draws on late-90s and early-2000s tech optimism: iMac G3 translucency, Frutiger Aero, chrome logos, early Flash sites, pop music videos and pager-era fashion. It is maximal, glossy and unapologetically fun. Revival Y2K (2020s) keeps the shine and playfulness but with cleaner layouts, so the result is nostalgic, not broken.

## Must
- Use shiny, dimensional materials: chrome or metallic gradients, iridescent and holographic fills, glossy bubble buttons.
- Use playful type: wide, rounded or futuristic display faces (stretched sans, bubbly, pixel accents) with a clean sans for body.
- Pair saturated "cyber" colors (hot pink, electric blue, lime, lilac) with silver.
- Add decorative elements: sparkles ✦, stars, orbs, grids in perspective, butterflies, swooshes.
- Mix flat UI with "objects": 3D-looking blobs, chrome hearts, translucent plastic.
- Wink at old web conventions: pixel badges, window chrome, marquees, but used on purpose.

## Must not
- No muted, beige or corporate palettes.
- No flat minimalism, which would empty the style of its point.
- Don't make it actually broken: use readable body text, a real grid under the chaos, and fast loads.
- No more than about 2 display fonts.

## Tokens
```css
:root {
  --bg: #f2f0ff;
  --fg: #12103a;
  --pink: #ff3fb4; --blue: #2d6bff; --lime: #c6ff3d; --lilac: #c9b6ff;
  --accent: var(--pink);    /* 2.8:1 on --bg: fills, glows and display text with a dark stroke only, never body text */
  --chrome: linear-gradient(180deg, #ffffff 0%, #c9ccd6 35%, #7d8291 50%, #e6e8ee 65%, #a9adb9 100%);
  --holo: linear-gradient(120deg, #ffd6f5, #c8f1ff, #e7ffcf, #f3d1ff, #ffd6f5);
  --gloss: linear-gradient(180deg, rgba(255,255,255,0.85) 0%, rgba(255,255,255,0) 55%);
  --font-display: "Syne", "Unbounded", "Michroma", system-ui, sans-serif;
  --font-body: "Manrope", system-ui, sans-serif;
  --step--1: 0.875rem; --step-0: 1rem; --step-1: 1.375rem; --step-2: 2.5rem; --step-3: clamp(3rem, 9vw, 7.5rem);
  --space: 8px;            /* 8 12 16 24 40 64 */
  --radius: 999px;         /* pills and bubbles; cards 24px */
  --radius-card: 24px;
  --shadow: 0 10px 30px rgba(45,107,255,0.25), inset 0 1px 0 rgba(255,255,255,0.9);
  --motion: 500ms cubic-bezier(.34,1.56,.64,1); /* bouncy */
}
```

## Layout patterns
- **Chrome logo hero**: the headline in chrome or holo gradient text, floating orbs and sparkles around it, on a perspective grid floor.
- **Window cards**: content in fake OS windows (title bar, ● ● ● buttons) with soft gloss.
- **Bubble nav**: glossy pill buttons in a row, with hover sparkle bursts.
- **Sticker collage**: a scrapbook of rotated items (badges, CD shapes, pixel icons) around one clear focal block.

## Signature moves
- Gradient text: `background: var(--chrome); -webkit-background-clip: text; color: transparent;` (keep a solid fallback color).
- A gloss highlight on the top half of buttons using `--gloss` as an overlay.
- Sparkle cursor trail or hover bursts (small, short).
- A perspective grid: `transform: perspective(500px) rotateX(60deg)` on a line grid.

## Search queries
- `y2k web design <subject>`
- `y2k aesthetic website chrome holographic`
- `frutiger aero website inspiration`
- Galleries: y2k aesthetic institute (cari.institute), dribbble.com (y2k), are.na (y2k / frutiger aero channels), godly.website

## Accessibility traps
- Chrome and holo gradient text often fails contrast. Use it only for display sizes, add a dark text stroke or shadow, and keep body text solid --fg.
- Pink or lime backgrounds with white text fail. Use --fg on bright fills.
- Sparkle trails, bounces and drifting orbs: turn them all off under `prefers-reduced-motion: reduce`.
- Decorative sparkles and stickers get `aria-hidden="true"`. Keep the DOM order sensible under the collage.
