# Design rules

Defaults for every design. A style file's Must / Must not rules and tokens override them; the accessibility numbers in `checks.md` are never overridden.

## Spacing
- One base unit (8px, 4px for dense UI). Every margin, padding and gap comes from its scale: 4 8 12 16 24 32 48 64 96 128.
- Proximity shows relationship: space inside a group is clearly smaller than space between groups (about half or less).
- A heading sits closer to the text it introduces than to the text above it.
- Outer margins are at least as large as the gutters. Fixed artboards: margins 5–8% of the width.
- Give the most important element the most empty space around it.

## Layout
- Everything aligns to a grid line or to another element. Columns: 12 wide screens, 8 tablet, 4 phone.
- One clear reading order, and it matches the DOM order.
- Three levels of hierarchy are usually enough. Separate them by at least two of: size, weight, colour, space.
- Repeat the same spacing, radius, border and alignment for the same kind of thing.
- Reflow by stacking in priority order; no horizontal scroll at 360px.
- Optical fixes beat maths: nudge circles, triangles and big type so they look aligned.

## Typography
- One type scale with a set ratio: 1.2 dense UI, 1.25–1.333 web, 1.5–1.618 posters and editorial.
- Body 16px or more, line height 1.4–1.6, line length 45–75 characters. Display line height 0.9–1.15.
- Tighten tracking slightly on large display type; open it on small capitals.
- Left-align anything longer than three lines.

## Colour theory
- **60-30-10**: dominant surface, secondary, accent. The accent marks what matters or what's clickable.
- **Harmony**, by mood: monochrome (quiet, premium), analogous (warm, unified), complementary (energy, one clear action), split-complementary (contrast, less harsh), triadic (playful; let one dominate).
- **Value first**: the hierarchy must still work in greyscale.
- Tint neutrals slightly toward the dominant hue. Avoid large areas of two saturated complements touching.
- Temperature: warm advances, cool recedes.
- Never carry meaning by colour alone; add a label, icon or shape. Keep success / warning / error distinct from the brand accent.
- Meanings vary by culture and industry; check the row in `industries.md`.

## Components and interaction
- Touch targets 44×44px or more. One primary action per view.
- Design the hover, focus, active, disabled, empty, loading and error states that apply.
