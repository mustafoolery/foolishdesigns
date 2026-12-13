# Brutalist

> Raw structure on show: default-looking type, hard borders, no decoration, honesty over polish.

## Philosophy
Named after béton brut ("raw concrete"). Web brutalism rejects the polished, template-driven, frictionless look of the modern web. It shows the material the page is made of: HTML, system fonts, borders, the grid. It is confident and sometimes confrontational. It treats ugliness as something to choose deliberately, never as a default. It is not "no design": every raw choice is intentional.

## Must
- Use system, mono or grotesque fonts, and set them big and blunt.
- Make structure visible: 1–4px solid borders, visible boxes and dividers, tables that look like tables.
- Use a high-contrast, very small palette: black, white, one raw accent at most.
- Use square corners everywhere.
- Underline links. Make hover states abrupt (invert colors, no easing).
- Allow asymmetry, overlap and a dense grid that you can see.
- Treat text as image: huge headlines, words broken across lines, all caps where it helps.

## Must not
- No gradients, soft shadows, blur, rounded corners or glass.
- No stock "SaaS hero" (centered headline + subhead + two pill buttons + screenshot).
- No easing or smooth scroll animation. Motion, if any, is instant or deliberately janky (steps()).
- No decorative illustration or icon sets. Use plain text labels or raw unicode (→ ■ ※).

## Tokens
```css
:root {
  --bg: #ffffff;
  --fg: #000000;
  --accent: #0000ee;       /* raw default link blue; alt: #ff0000 or #00ff00 for bg blocks only */
  --muted: #e5e5e5;
  --font-display: "Arial Black", "Helvetica Neue", Arial, sans-serif;
  --font-body: ui-monospace, "Courier New", monospace;
  --step--1: 0.8125rem; --step-0: 1rem; --step-1: 1.5rem; --step-2: 3rem; --step-3: clamp(3.5rem, 12vw, 11rem);
  --space: 8px;            /* use multiples: 8 16 24 48 96 */
  --border: 2px solid var(--fg);
  --radius: 0;
  --shadow: none;          /* or a hard offset: 6px 6px 0 var(--fg) used rarely */
  --motion: 0ms;
}
```

## Layout patterns
- **Index table**: the page is a bordered table or list of entries (date | title | type | →). Rows invert on hover.
- **Giant word hero**: one word or a short phrase at 12–20vw that bleeds off the edge, with small mono metadata in a corner.
- **Exposed grid**: visible column lines (borders or background-image lines). Content snaps into cells with uneven spans.
- **Raw document**: it looks like unstyled HTML (Times or the system font, blue links, `<hr>`) but with deliberate scale and placement.

## Signature moves
- Hover that inverts a whole row or block (bg ↔ fg).
- A marquee or ticker in mono, set with `steps()`.
- Visible metadata: timestamps, word counts, file sizes, coordinates.
- A cursor or selection color in the accent: `::selection { background: var(--accent); color: var(--bg); }`.

## Search queries
- `brutalist web design examples <subject>`
- `site:brutalistwebsites.com <subject>`
- `raw html aesthetic website <subject>`
- Galleries: brutalistwebsites.com, hoverstat.es (filter brutal), siteinspire.com (tag: brutalist)

## Accessibility traps
- Huge display type that breaks words: keep the real text in the DOM in order, and use `aria-label` only if you split letters into spans.
- Pure-color backgrounds such as #00ff00 with white text fail contrast. Use black text on bright accents.
- Inverted hover is the only affordance: also keep the underline or arrow so it doesn't rely on hover (touch, keyboard).
- Don't remove focus outlines. Make them part of the look: `outline: 3px solid var(--accent); outline-offset: 2px`.
