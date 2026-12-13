# Memphis

> 1980s Milan chaos: squiggles, confetti, clashing pastels and brights, bold patterns, deliberately "bad taste".

## Philosophy
The Memphis Group (Milan, 1981, Ettore Sottsass) rebelled against "good taste" modernism. They used laminate patterns, clashing colours, toy-like geometry and humour. It is anti-rational and joyful: objects as characters, decoration as the point. On screen it means pattern-heavy, colourful and playful compositions. Underneath, there must still be a clear focal point, or it's just noise.

## Must
- Use clashing, bold-plus-pastel colour: hot pink, teal, yellow, lilac, coral, black.
- Use pattern as surface: squiggles, confetti dots, terrazzo, zigzags, stripes, grids of dots ("Bacterio" laminate feel).
- Use floating geometric objects: cylinders, half-circles, triangles, squiggle lines. Many at various angles.
- Use black outlines and flat fills, with occasional hard drop shadows.
- Use chunky, quirky display type (geometric, rounded or bold condensed) with a plain sans for body.
- Make it busy but anchored: one clear focal block sits on top of the chaos.

## Must not
- No muted, earthy or corporate palettes.
- No gradients, glass or realistic shadows.
- No strict Swiss grids made visible. Things float and tilt.
- No unlimited chaos. Leave a calm area behind the text.

## Tokens
```css
:root {
  --bg: #fff6e8;
  --fg: #111111;
  --pink: #ff5fa2; --teal: #1fb5ac; --yellow: #ffd23f; --lilac: #b49cff; --coral: #ff7b54;
  --accent: var(--pink);
  --font-display: "Rubik Mono One", "Bungee", "Archivo Black", system-ui, sans-serif;
  --font-body: "DM Sans", system-ui, sans-serif;
  --step--1: 0.875rem; --step-0: 1rem; --step-1: 1.375rem; --step-2: 2.5rem; --step-3: clamp(3rem, 9vw, 7rem);
  --space: 8px;            /* 8 12 16 24 40 64 */
  --border: 3px solid var(--fg);
  --radius: 0;             /* shapes provide the curves */
  --shadow: 6px 6px 0 var(--fg);
  --squiggle: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='12'%3E%3Cpath d='M0 6 Q10 0 20 6 T40 6' fill='none' stroke='%23111' stroke-width='2.5'/%3E%3C/svg%3E");
  --dots: radial-gradient(var(--fg) 2px, transparent 2.5px) 0 0 / 18px 18px;
  --motion: 400ms cubic-bezier(.34,1.56,.64,1);
}
```

## Layout patterns
- **Confetti field**: a background scattered with shapes and squiggles. The central content sits in a flat block with an outline and hard shadow.
- **Pattern blocks**: the page is split into blocks, each filled with a different pattern or colour, with type sitting on solid patches.
- **Object stack**: a "sculpture" made of stacked geometric shapes (half-circle on a cylinder on a triangle) as the hero image.
- **Tilted cards**: content cards rotated -3° to 4°, overlapping slightly.

## Signature moves
- Squiggle lines as dividers and underlines (`--squiggle` repeated on the x-axis).
- A dot-grid or terrazzo pattern on a block.
- Hover wiggles or rotates a shape slightly.
- A black outline plus a hard shadow on the main container.

## Search queries
- `memphis design poster <subject>`
- `memphis style website 80s pattern`
- `memphis group pattern graphic design`
- Galleries: behance.net (memphis design), dribbble.com (memphis pattern), are.na (memphis group), fontsinuse.com

## Accessibility traps
- Text over patterns: always put text on a solid fill (patterns behind, never under, the text).
- Pink and teal with white text fail. Use black text on bright fills.
- Too many floating shapes can confuse focus order. Shapes are decorative: `aria-hidden`, or CSS-only.
- Wiggle and bounce motion: turn it off under reduced motion.
