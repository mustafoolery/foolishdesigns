# Plan template

Fill this in and show it to the user. Keep it to about 30 lines.

```
FORMAT: <format>   STYLE: <style> (base) [+ <accent style>]
BUILDING: <one line: what it is, for whom>
TARGET: <code in this repo / index.html / artifact / Figma / Framer>

INSPIRATION (what I'm taking)
- <url>: <observation>
- <url>: <observation>
- <url>: <observation>

COMPOSITION: <name from composition.md> because <one line>; runner-up <name>
- Focal point: <element> at <x%, y%>; eye path <first → second → third>

LAYOUT
- Grid: <n cols, gutter, max width; how it changes at ≤640 / ≤1024 / >1024>
- Sections, top to bottom:
  1. <section>: <layout pattern from the style file, plus the key content>
  2. ...

PALETTE: <source: brand / style tokens / generated>  <coolors link>
IMAGES: <none, or count + provider + the queries used>
INDUSTRY: <row used>: must-have content <list>

TOKENS (from styles/<style>.md, with any tweaks)
- Color: bg <hex>, fg <hex>, accent <hex>, [others]
- Type: display <font>, body <font>, scale <e.g. 14/16/24/48/120>
- Space: <base unit and scale>
- Edges: <radius, border, shadow>
- Motion: <none / what moves, how fast>

SIGNATURE MOVES (2–3 from the style file that make it unmistakable)
- ...

RISKS
- <accessibility trap and how I'll handle it>
```

Rules:
- Add the plan items listed under "Plan adds" in the format file.
- Every token must come from the style file or be justified by an inspiration note.
- Use the style's own layout pattern names, so the plan can be checked against the file.
- Name any content gaps, such as "placeholder copy" or "no real images", so the user knows about them.
