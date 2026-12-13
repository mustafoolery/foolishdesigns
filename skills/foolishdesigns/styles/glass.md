# Glass

> Soft depth: frosted translucent layers over rich color fields, light, airy and dimensional.

## Philosophy
Glassmorphism comes from macOS Big Sur, iOS and Windows Fluent's acrylic, and more recently "liquid glass". It creates hierarchy through layered translucency instead of flat boxes. Panels feel like frosted glass floating over light and color. The content stays the hero; the material just shows depth and context. Done well it feels calm and premium. Done badly it's unreadable.

## Must
- Put vivid, soft color behind the glass: blurred gradient blobs, a mesh gradient, or a photo. Glass needs something to frost.
- Make panels semi-transparent (white 10–25% on dark, or 50–70% on light) with `backdrop-filter: blur(16–32px) saturate(140%)`.
- Give each panel a 1px light border (white at 20–40%) to catch the "edge light".
- Use a large radius (16–28px) and soft, wide, low-opacity shadows.
- Use a clean geometric sans with medium weights.
- Keep the layer count low: background → glass → content. Two glass levels at most.

## Must not
- No glass on glass on glass. No more than 2 levels.
- No small body text directly on busy, uneven backgrounds without a solid enough panel.
- No hard black outlines or offset shadows.
- No flat dull backgrounds. Without color behind it, glass looks like grey boxes.

## Tokens
```css
:root {
  --bg: #0e1020;
  --blob-1: #7b5cff; --blob-2: #00c2ff; --blob-3: #ff6ad5;
  --glass: rgba(255,255,255,0.12);
  --glass-strong: rgba(255,255,255,0.20);
  --glass-border: rgba(255,255,255,0.28);
  --fg: #ffffff;
  --muted: rgba(255,255,255,0.72);
  --accent: #8ef0ff;
  --font: "Plus Jakarta Sans", "Inter", system-ui, sans-serif;
  --step--1: 0.875rem; --step-0: 1rem; --step-1: 1.25rem; --step-2: 2rem; --step-3: clamp(2.75rem, 6vw, 5rem);
  --space: 8px;            /* 8 12 16 24 32 48 80 */
  --blur: blur(24px) saturate(150%);
  --radius: 22px;
  --shadow: 0 20px 60px rgba(0,0,0,0.35);
  --motion: 400ms cubic-bezier(.2,.8,.2,1);
}
```

## Layout patterns
- **Floating hero card**: a centered or offset glass panel holding the headline and CTA over large, slowly drifting color blobs.
- **Glass dashboard**: a sidebar and widget panels as glass over one ambient gradient, with consistent gaps.
- **Stacked layers**: overlapping panels at slight offsets to show depth (two levels at most).
- **Glass nav bar**: a sticky top bar with blur that content scrolls under.

## Signature moves
- Blurred blobs animated very slowly (20–40s loops) behind the content.
- A highlight on the top edge: `box-shadow: inset 0 1px 0 rgba(255,255,255,0.35)`.
- Noise texture at 3–5% opacity on the glass to avoid banding.
- Hover raises the panel: a stronger glass fill and a slight lift.

## Search queries
- `glassmorphism website <subject>`
- `frosted glass ui design dashboard`
- `liquid glass ui inspiration <subject>`
- Galleries: dribbble.com (glassmorphism), godly.website, awwwards.com, hype4.academy glass generator (for tuning values)

## Accessibility traps
- Contrast changes as the background moves. Test text over the brightest blob, and raise the panel opacity until it passes at worst case.
- `backdrop-filter` is unsupported or slow in some places. Use `@supports not (backdrop-filter: blur(1px))` and fall back to a solid rgba(20,22,40,0.85).
- Drifting blobs: stop them under `prefers-reduced-motion: reduce`.
- Users with `prefers-reduced-transparency: reduce` should get solid panels.
