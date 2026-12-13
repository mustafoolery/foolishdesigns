# Swiss (International Typographic Style)

> Objective clarity: strict grid, sans-serif type, asymmetric balance, content as the image.

## Philosophy
Swiss design came out of 1950s Zurich and Basel (Müller-Brockmann, Hofmann, Ruder). It believes design should communicate objectively. The grid is a moral tool: it brings order, neutrality and readability. Type carries the layout. White space is active, not empty. Decoration is unnecessary because good proportions are the beauty.

## Must
- Use a strict modular grid (12 columns, or 6 for simpler work) with consistent gutters. Everything aligns to it.
- Use a neo-grotesque sans (the Helvetica / "Neue Haas" feel; on the web use Schibsted Grotesk or Hanken Grotesk, since Inter reads as a generic default). One family, with contrast from weight and size.
- Set text flush-left, ragged-right. Never justify, never center body text.
- Use asymmetric layouts that balance large type against open space.
- Keep a clear hierarchy through scale jumps (e.g. 16 → 64 → 160), not through color.
- Use a limited palette: white/off-white, black, one strong primary (red is classic).

## Must not
- No centered, symmetrical "hero" layouts.
- No mixing type families. No script or display novelty fonts.
- No drop shadows, textures, rounded cards or gradients.
- No ornament. If an element carries no information, remove it.

## Tokens
```css
:root {
  --bg: #f4f4f0;
  --fg: #111111;
  --accent: #e30613;       /* Swiss red; use for big shapes and key type, not small body text on red */
  --rule: #111111;
  --font: "Schibsted Grotesk", "Helvetica Neue", Helvetica, Arial, sans-serif;
  --w-regular: 400; --w-bold: 700;
  --step--1: 0.75rem; --step-0: 1rem; --step-1: 1.25rem; --step-2: 2.5rem; --step-3: 4rem; --step-4: clamp(4.5rem, 11vw, 10rem);
  --leading-tight: 0.95; --leading-body: 1.45;
  --tracking-display: -0.03em;
  --cols: 12; --gutter: 24px; --margin: clamp(16px, 4vw, 64px);
  --space: 8px;            /* 8 16 24 32 48 64 96 128 */
  --rule-w: 1px;
  --radius: 0;
  --motion: 200ms ease-out; /* only small opacity/position changes */
}
```

## Layout patterns
- **Poster hero**: a huge headline in the top-left over 8–10 columns. A small info block (date, place, details) sits in a narrow column bottom-right. One red geometric shape (circle or bar) sits on the grid.
- **Column text**: body set in 4–5-column measures (about 60–70ch). Section labels in a narrow left column, aligned to the baseline of the content.
- **Numbered index**: items numbered 01–n in a large weight, with thin rules between them and the grid visible through the alignment.
- **Typographic grid**: blocks of data (schedule, specs) in a tight table with hairline rules and tabular numbers.

## Signature moves
- One bold geometric shape in red that interacts with the type.
- Tight negative tracking on display type. Lowercase or sentence case, rarely all caps.
- Hairline rules that run the full column width.
- `font-variant-numeric: tabular-nums` for all data.

## Search queries
- `swiss style web design grid <subject>`
- `international typographic style website`
- `müller-brockmann inspired poster <subject>`
- Galleries: swissted.com (posters), siteinspire.com (tag: swiss / grid), typewolf.com, fontsinuse.com (Helvetica, Akzidenz)

## Accessibility traps
- Thin weights at small sizes: body text 16px minimum, weight 400 or more.
- Red text on off-white is about 4.4:1: large text (24px+, or 19px bold) only. Small labels use --fg.
- Ragged layouts can scramble the DOM order. Keep the source in reading order and position with CSS grid.
- Huge type at 10rem must not cause horizontal scroll at 360px. Use clamp().
