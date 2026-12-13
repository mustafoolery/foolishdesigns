# Composition

Pick the composition before drawing the layout. It decides where the eye lands and what it reads next.

## Choose
1. **Job**: one thing to feel, a sequence to read, many things to compare, or a ceremony/brand mark?
2. **Content**: how many elements, how much text, and is there a strong image or shape?
3. **Canvas**: tall, wide, square, or scrolling.
4. **Style**: its Must / Must not rules remove options (swiss rules out centred; art-deco wants symmetry).

Shortlist two that fit, pick one, and give the reason in one line. Don't default to the same one every time. A scrolling page may use a different one per section, three at most.

## The options

| Composition | Best for | Avoid when | How to place it |
|---|---|---|---|
| Rule of thirds | a photo or one subject plus a headline; social, hero | dense data; formal symmetry | focal point on an intersection of lines at 33.33% and 66.67% |
| Golden ratio split | editorial pages, main + sidebar, calm asymmetry | more than two zones of equal weight | split 61.8 / 38.2: `grid-template-columns: 1.618fr 1fr`; on a poster, the break at 38.2% or 61.8% height |
| Golden spiral | one hero with details that lead into it | UI, tables, text-heavy layouts | nest golden splits, each in the smaller part of the last; focal point at the tightest turn, about 72% / 72% (mirror as needed) |
| Diagonal / golden triangle | motion, energy, sport, music | calm or trust-first subjects (health, finance, legal) | main axis corner to corner; secondary elements on perpendiculars from the other corners |
| Centred symmetry | one message, ceremony, luxury, launches | lists; styles that forbid it | shared central axis; optical centre slightly above middle (about 45% height) |
| Radial | a central object with orbiting facts | long copy | elements on rings or spokes around one point |
| Modular grid | dashboards, apps, catalogues, schedules | a single-message piece | equal modules; a larger item spans whole modules |
| Big type / negative space | strong short headline, no good image | lots of required content | one element takes 50–70% of the canvas, or is small inside 60%+ empty space |
| Z-pattern | sparse landing page or ad: logo, nav, hero, action | long reading | top-left → top-right → bottom-left → bottom-right, action last |
| F-pattern | articles, docs, search results, long lists | posters, hero sections | headings and key words on the left edge |
| Frame within a frame | drawing the eye into an image or offer | small canvases already tight | a border, shape or crop encloses the focal point |

## Combine with
- **Rule of odds**: 3 or 5 repeated items look more natural than 2 or 4. Never invent or drop content to get there.
- **One focal point**: the largest, highest-contrast thing sits where the composition points. Nothing else competes.
- **Lead the eye**: faces, arrows, diagonals and reading direction point into the content, not off the canvas.
- **Balance**: a large quiet shape can be balanced by a small dense or saturated one on the other side.

## Verify
On the rendered screenshot, say where the focal point actually landed (x%, y%) and compare it with the target. More than about 5% off: move it, or change the plan.
