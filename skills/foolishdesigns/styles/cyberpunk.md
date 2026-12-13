# Cyberpunk

> High tech, low life: neon on darkness, glitch, HUD interfaces, angular chrome, rain-soaked city energy.

## Philosophy
Cyberpunk comes from Gibson's Neuromancer, Blade Runner, Akira, Ghost in the Shell and Shadowrun, and from 2020s game UI. It shows a future of dense cities, megacorps, hackers and neon advertising. Visually it is dark, saturated and layered with information: HUDs, warnings, Japanese and English signage, and corrupted data. It feels dangerous, electric and kinetic. It is the night-time version of the future, where Y2K is the daytime one.

## Must
- Use a near-black base with 1–2 neon accents (cyan + magenta is classic, or acid yellow) plus a warning red.
- Use angular geometry: clipped corners (`clip-path` 45° cuts), slanted panels, brackets [ ], and thin tech lines.
- Use HUD details: coordinates, IDs, small mono labels, progress bars, barcodes, warning stripes.
- Use condensed or techno display type (Orbitron / Rajdhani / Chakra Petch feel) with a mono for data.
- Add glow on neon elements (text-shadow and box-shadow in the same hue).
- Add glitch effects in moderation: an RGB split on the headline, a scanline, an occasional skew.

## Must not
- No pastel or warm cosy palettes. No rounded friendly cards.
- No neon everywhere: most of the screen stays dark, and neon marks what matters.
- No constant glitching or flicker (legibility and seizure risk).
- No light backgrounds, except deliberate yellow "warning" panels.

## Tokens
```css
:root {
  --bg: #07060d;
  --panel: #110f1f;
  --fg: #e6f7ff;
  --cyan: #00f0ff;         /* about 13:1 on --bg */
  --magenta: #ff2bd6;      /* about 6:1 on --bg: large text and accents */
  --yellow: #f5ff00;       /* black text only */
  --red: #ff3b3b;
  --accent: var(--cyan);
  --font-display: "Orbitron", "Rajdhani", "Chakra Petch", system-ui, sans-serif;
  --font-body: "Rajdhani", "Inter", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", "Share Tech Mono", ui-monospace, monospace;
  --step--1: 0.8125rem; --step-0: 1.0625rem; --step-1: 1.375rem; --step-2: 2.5rem; --step-3: clamp(3rem, 9vw, 7.5rem);
  --tracking-display: 0.06em;
  --space: 8px;            /* 4 8 16 24 40 64 */
  --cut: polygon(0 0, calc(100% - 16px) 0, 100% 16px, 100% 100%, 16px 100%, 0 calc(100% - 16px));
  --glow: 0 0 6px currentColor, 0 0 18px color-mix(in srgb, currentColor 50%, transparent);
  --stripes: repeating-linear-gradient(-45deg, var(--yellow) 0 12px, #000 12px 24px);
  --radius: 0;
  --motion: 150ms steps(3);
}
```

## Layout patterns
- **HUD hero**: a big glitch headline with corner brackets around the viewport, small mono readouts in the corners (coords, time, ID), and a scanline overlay.
- **Terminal panels**: content in cut-corner panels with thin neon borders and label tabs on top (`// SECTION_02`).
- **Neon signage poster**: stacked vertical Japanese/English signage blocks, a city silhouette or grid floor, and one strong neon title.
- **Warning band**: a full-width yellow/black stripe band with a mono alert text for CTAs or announcements.

## Signature moves
- An RGB split on hover or load: two pseudo-element copies offset ±2px in cyan and magenta, briefly.
- Cut corners on every panel and button (`clip-path: var(--cut)`).
- Mono micro-labels: `SYS://`, `ID-0472`, `[ONLINE]`.
- Warning stripes (`--stripes`) as section breaks.

## Search queries
- `cyberpunk ui design <subject>`
- `cyberpunk poster neon <subject>`
- `sci-fi hud interface web design`
- Galleries: dribbble.com (cyberpunk ui), artstation.com (cyberpunk ui / hud), behance.net (cyberpunk poster), hudsandguis.com

## Accessibility traps
- Glitch and flicker: never more than 3 flashes per second, run once or on hover, and turn everything off under `prefers-reduced-motion`.
- Magenta on near-black is fine for large text but weaker for small text. Use --fg or cyan for body and small labels.
- Glow blurs letter shapes. Keep the glow on display text, not paragraphs.
- Decorative HUD readouts and fake Japanese signage get `aria-hidden`. Don't use machine-translated Japanese as real content.
- Yellow warning panels take black text only.
