# Minimal

> Less, but better: restraint, generous space, quiet materials, every element earns its place.

## Philosophy
This draws on Dieter Rams ("Weniger, aber besser") and Japanese ma (間, meaningful empty space), as seen at Muji, Aesop and Teenage Engineering's quieter work. Minimalism is not emptiness; it is reduction to what matters. Space, proportion and material carry the emotion. Calm comes from consistency: one alignment, one type family, a handful of tones.

## Must
- Use generous whitespace. Content should take well under half the viewport on large screens.
- Use one type family (a refined sans or a quiet serif) in 2–3 sizes and 2 weights at most.
- Use a near-monochrome, warm or cool neutral palette. One muted accent, used rarely.
- Give the content a single strong alignment axis.
- Use subtle detail: hairlines, small labels, precise spacing.
- Use slow, soft motion if any (opacity and small translate).

## Must not
- No more than one call to action per view.
- No bright saturated colors, heavy shadows, borders on everything, or busy imagery.
- No decorative icons, badges or counters.
- No dense grids of cards. Prefer one item at a time.

## Tokens
```css
:root {
  --bg: #f7f6f3;
  --fg: #232220;
  --muted: #6e6a63;        /* about 5:1 on --bg */
  --line: #e3e0da;
  --accent: #5a6b5d;       /* muted sage; use sparingly */
  --font: "Hanken Grotesk", "Helvetica Neue", system-ui, sans-serif;
  --w-light: 300; --w-regular: 400; --w-medium: 500;
  --step--1: 0.8125rem; --step-0: 1rem; --step-1: 1.25rem; --step-2: clamp(2rem, 4vw, 3rem);
  --tracking-label: 0.08em;
  --space: 8px;            /* 8 16 32 64 128 192 */
  --radius: 0;             /* or 2px */
  --shadow: none;
  --motion: 600ms cubic-bezier(.2,.0,.0,1);
}
```

## Layout patterns
- **Single object hero**: one image or product, centered or offset, with a short line of text and one quiet link.
- **Label/value list**: small uppercase labels in a narrow left column and values on the right, separated by hairlines.
- **Slow scroll sections**: each section takes a whole viewport and shows one idea.
- **Quiet footer**: a single row of small text links, lots of space above.

## Signature moves
- Uppercase micro labels with wide tracking (`--tracking-label`).
- Hairline rules in --line instead of boxes.
- Images with lots of space around them and no frame.
- Links styled as plain text with a thin underline that appears on hover.

## Search queries
- `minimal website design <subject>`
- `dieter rams inspired web design`
- `japanese minimalist website <subject>`
- Galleries: minimal.gallery, siteinspire.com (tag: minimal), awwwards.com (minimal), land-book.com

## Accessibility traps
- Light-grey text on off-white is the classic failure. --muted must stay ≥ 4.5:1; never go lighter for body text.
- Light weights (300) only at 20px and above.
- Hidden affordances: links need an underline or clear position, not only a hover state.
- Hairline focus rings disappear. Use `outline: 2px solid var(--fg); outline-offset: 4px`.
