# Neo-brutalist

> Brutalism's friendly cousin: flat saturated color blocks, thick black outlines, hard offset shadows, playful.

## Philosophy
Neo-brutalism (seen at Gumroad, Figma community, many indie products) keeps brutalism's honesty: hard edges, visible outlines, no fake depth. Then it adds joy: loud flat colors, chunky shapes and toy-like interactions. It feels hand-made and approachable rather than corporate. Each element is a physical sticker or card you could pick up.

## Must
- Put thick black outlines (2–4px) on every surface: cards, buttons, inputs, images.
- Use hard offset shadows with no blur (e.g. `4px 4px 0 #000`).
- Use flat, saturated, slightly off-key fills (lemon, pink, mint, lilac, orange) against a cream or white base.
- Use bold grotesque or rounded sans display type, often big and chunky.
- Make interactions tactile: on press, the element moves into its shadow (translate by the shadow offset, shadow → 0).
- Use small to moderate corner radius (0–12px). Pick one and keep it consistent.

## Must not
- No gradients, blur, glass or soft shadows.
- No muted or pastel-grey corporate palettes. No more than about 5 fills.
- No thin 1px hairlines as the main structure.
- No photo-heavy layouts without frames. Every image gets the outline and shadow treatment.

## Tokens
```css
:root {
  --bg: #fffdf5;
  --fg: #000000;
  --yellow: #ffe14d; --pink: #ff8fc7; --mint: #7cf2c4; --lilac: #b9a3ff; --orange: #ff9a3c;
  --accent: var(--yellow);
  --font-display: "Space Grotesk", "Archivo Black", system-ui, sans-serif;
  --font-body: "Figtree", system-ui, sans-serif;
  --step--1: 0.875rem; --step-0: 1rem; --step-1: 1.375rem; --step-2: 2.25rem; --step-3: clamp(3rem, 8vw, 6.5rem);
  --space: 8px;            /* 8 12 16 24 32 48 72 */
  --border: 3px solid var(--fg);
  --radius: 10px;
  --shadow: 5px 5px 0 var(--fg);
  --shadow-press: 0 0 0 var(--fg);
  --motion: 120ms cubic-bezier(.3,.7,.4,1.5); /* slight overshoot */
}
```

## Layout patterns
- **Sticker hero**: a big headline with one word highlighted in a colored box. Rotated badges or stickers (-4° to 6°) overlap the edges.
- **Bento of colored cards**: a grid of outlined cards, each with its own fill, with uneven sizes.
- **Pricing blocks**: outlined columns in different fills. The recommended plan is raised with a bigger shadow and a rotated "Popular" badge.
- **Marquee band**: a full-width colored strip with outlined text scrolling.

## Signature moves
- Press interaction: `:active { transform: translate(5px,5px); box-shadow: var(--shadow-press); }`.
- Highlighted words: an inline `<mark>` with a fill, an outline, and a small rotation.
- Hand-drawn-ish shapes or blobs as SVG with a black stroke.
- Emoji or simple pictograms in outlined circles as icons.

## Search queries
- `neo brutalism web design <subject>`
- `neubrutalism ui landing page`
- `neo-brutalist dribbble <subject>`
- Galleries: dribbble.com (neubrutalism), godly.website, land-book.com, gumroad.com (live reference)

## Accessibility traps
- White text on yellow, mint or pink fails. Use black text on every fill.
- Rotated text above about 6° hurts reading. Keep rotations to badges, not paragraphs.
- Overshoot motion: wrap it in `@media (prefers-reduced-motion: no-preference)`.
- Focus ring must differ from the outline: use an extra offset ring, `outline: 3px dashed var(--fg); outline-offset: 4px`.
