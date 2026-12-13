# Art Deco

> Machine-age glamour: symmetry, gold on black, stepped geometry, sunbursts, tall elegant capitals.

## Philosophy
Art Deco (1920s–30s: Paris 1925 expo, the Chrysler building, Cassandre posters, ocean liners) celebrated modernity, speed and luxury. It took geometry from cubism and machines and made it ornamental and opulent. Symmetry and verticality suggest skyscrapers and ceremony. Ornament is welcome, but it is geometric, repeating and precise. It should feel expensive, festive and confident.

## Must
- Use strong symmetry and a central axis. Compositions are frontal and monumental.
- Use geometric ornament: sunbursts, fans, chevrons, stepped (ziggurat) forms, concentric arcs, and thin parallel lines.
- Use a rich palette: black or deep emerald/navy with metallic gold. Cream for paper versions.
- Use tall, high-contrast display capitals (Poiret / Limelight / Josefin-style geometric caps) with wide letter-spacing.
- Frame content with fine gold line borders and double rules, with stepped or notched corners.
- Use a vertical rhythm with tall proportions.

## Must not
- No casual or rounded UI, no emoji, no bubbly type.
- No random asymmetry. Break symmetry once at most, on purpose.
- No bright saturated primaries or neon. No flat lifeless greys.
- No gold body text at small sizes (readability). Gold is for display type, lines and ornament.

## Tokens
```css
:root {
  --bg: #0d0d0d;
  --bg-alt: #0f3b33;       /* deep emerald */
  --fg: #f3ead7;           /* cream */
  --gold: #c9a24a;         /* about 8.1:1 on --bg; OK for large display, still prefer --fg for body */
  --gold-light: #e7c97a;
  --gold-grad: linear-gradient(180deg, #f2d98c 0%, #c9a24a 45%, #8c6a23 100%);
  --accent: var(--gold);
  --font-display: "Poiret One", "Limelight", "Josefin Sans", serif;
  --font-body: "Josefin Sans", "Montserrat", system-ui, sans-serif;
  --tracking-display: 0.18em;
  --step--1: 0.8125rem; --step-0: 1rem; --step-1: 1.375rem; --step-2: 2.5rem; --step-3: clamp(3.5rem, 9vw, 8rem);
  --space: 8px;            /* 8 16 24 40 64 96 */
  --line: 1px solid var(--gold);
  --radius: 0;             /* use stepped/notched corners via clip-path instead */
  --shadow: none;
  --motion: 700ms cubic-bezier(.2,.7,.1,1);
}
```

## Layout patterns
- **Grand portal**: a centered title framed by a stepped arch or double gold border, with a sunburst rising from behind it and details in small spaced caps below.
- **Symmetric triptych**: three vertical panels, with the center one taller (skyscraper silhouette).
- **Ticket / invitation**: notched corners, double rules, centered stacked text with ornaments between lines (◆ ✦ ━).
- **Banded frieze**: horizontal bands of chevrons or fans separating sections.

## Signature moves
- An SVG sunburst: thin rays radiating from behind the focal element.
- Stepped corners: `clip-path: polygon(...)` with 2–3 notches.
- Gold gradient on display type only (`background-clip: text`, with a solid gold fallback).
- Diamond dividers: `◆` between rules.

## Search queries
- `art deco poster design <subject>`
- `art deco website design`
- `great gatsby style invitation geometric gold`
- Galleries: behance.net (art deco), fontsinuse.com (art deco), pinterest/are.na boards for Cassandre-style posters, the-brandidentity.com

## Accessibility traps
- Wide-tracked thin caps are hard to read at small sizes. Use them for display only, and set body in a regular sentence-case sans.
- Gold-gradient text: the darkest stop must still pass on the background. Keep a solid fallback colour.
- Ornament and sunbursts get `aria-hidden`. Don't put text over the rays without a solid panel.
- Symmetric centered text: keep body paragraphs left-aligned when they're longer than 2 lines.
