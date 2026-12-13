# Bauhaus

> Form follows function: primary colours, circle-square-triangle geometry, sans-serif type, art and industry united.

## Philosophy
The Bauhaus school (Weimar, Dessau and Berlin, 1919–1933: Gropius, Kandinsky, Albers, Moholy-Nagy, Bayer) set out to unite art, craft and industry. It reduced form to elementary geometry and pure colour, believing these were universal and could be mass-produced. Type and image work as one construction. Composition is dynamic: diagonals, overlap and tension, not static symmetry. It is playful but rigorous: every shape is doing structural work.

## Must
- Build from elementary shapes: circle, square, triangle, bars and quarter-circles. Large and flat, overlapping deliberately.
- Use primaries plus black on off-white: red, yellow, blue. (Kandinsky's pairing: yellow ↔ triangle, red ↔ square, blue ↔ circle.)
- Use a geometric sans (Futura / Josefin / "Bayer universal" feel), often lowercase. Bold weights for display.
- Compose dynamically: diagonals (often 15° to 45°), asymmetry, type rotated 90°, and elements touching or crossing.
- Treat type as structure: big letters and numbers used as shapes, and text set along bars.
- Use solid flat fills only.

## Must not
- No gradients, shadows, textures, or rounded "friendly UI" cards.
- No serif fonts or script. No decorative ornament that isn't geometric.
- No pastel or muted secondary colours as the main palette (a little grey is fine).
- No centered, symmetrical, static compositions.

## Tokens
```css
:root {
  --bg: #f1ece1;           /* paper */
  --fg: #111111;
  --red: #d42a20;          /* white text on red is about 5.1:1: OK */
  --yellow: #f4c20d;       /* black text only on yellow */
  --blue: #1f4e9c;         /* white text on blue is about 8:1 */
  --accent: var(--red);
  --font-display: "Josefin Sans", "Futura", "Century Gothic", sans-serif;
  --font-body: "Jost", "Futura", system-ui, sans-serif;
  --w-display: 700;
  --step--1: 0.875rem; --step-0: 1rem; --step-1: 1.5rem; --step-2: 3rem; --step-3: clamp(4rem, 12vw, 10rem);
  --case-display: lowercase;
  --space: 8px;            /* 8 16 24 40 64 104 */
  --radius: 0;             /* circles are real circles (50%), everything else square */
  --shadow: none;
  --angle: -15deg;
  --motion: 300ms cubic-bezier(.6,0,.2,1);
}
```

## Layout patterns
- **Constructivist poster**: a giant circle anchors one corner, a diagonal bar cuts across, the title is set along the bar, and the details sit in a small block aligned to a strong vertical.
- **Primary grid**: a page split into blocks of red, yellow, blue and off-white with heavy black dividers (Mondrian-adjacent, but with Bauhaus type).
- **Type as shape**: one huge letter or number fills half the composition, with smaller content tucked into its counters and gaps.
- **Rotated column**: a vertical title running bottom-to-top along the left edge, with content to its right.

## Signature moves
- A circle, a square and a triangle all present, in their colours.
- Lowercase geometric headlines (Bayer's "universal" idea).
- Heavy black rules and bars as both structure and decoration.
- Hover and transition by rotating or sliding shapes, never by fading.

## Search queries
- `bauhaus poster design <subject>`
- `bauhaus inspired website <subject>`
- `herbert bayer typography geometric poster`
- Galleries: bauhaus-movement.com, fontsinuse.com (Futura), behance.net (bauhaus poster), siteinspire.com (geometric)

## Accessibility traps
- White text on yellow fails badly. Yellow only takes black text.
- Rotated text: keep essential info (date, place, CTA) horizontal. Rotate only the title or decoration.
- Shapes layered over text: check contrast where text crosses each fill.
- Decorative shapes get `aria-hidden="true"` (or are CSS-only) so screen readers skip them.
