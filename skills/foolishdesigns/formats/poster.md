# Poster

## Use for
Event and gig posters, flyers, announcements, print or screen art with a fixed size. It works as one image, not something you scroll.

## Plan adds
- **Size and ratio**: default is portrait 2:3 at 1200×1800 CSS px (18×24in print feel). Other options: A-series 1:√2 (1240×1754), square 1080×1080, or story 1080×1920. Use whatever size the user gives.
- **Three-metre read**: the one thing someone should read from across the room (usually the title), then the second (date and place), then everything else.
- **Focal device**: the single image, shape or type treatment that carries the poster.

## Build
- A single HTML file with a fixed artboard: `.poster { width: 1200px; height: 1800px; overflow: hidden; position: relative; }`. Center it on a neutral page background, and scale it to fit the viewport with CSS (`transform: scale(...)` from a small inline script, or `zoom`) so it can be previewed. Don't let the poster reflow.
- Add `@page { size: 1200px 1800px; margin: 0 }` and print styles so it prints as one page.
- Prefer vector: CSS shapes, SVG and web fonts. Use photos only if the user gives them or the style and industry call for them, sourced through `reference/assets.md` and graded to the palette.
- Required content: title, date/time, place, and one line of supporting info (price, lineup, URL). Leave out anything the brief doesn't give, rather than inventing specifics. If you need a placeholder, mark it as one: "[venue]".
- Claude Code: save as `poster.html` (or `<slug>-poster.html`). Find a headless Chromium as described in `reference/targets.md`. If one is available, also export a PNG: `chrome-headless-shell --headless --screenshot=poster.png --window-size=1200,1800 --hide-scrollbars file://<abs path>?export`, with a `?export` flag that turns off preview scaling. Look at the PNG.
- claude.ai: an HTML artifact with the same fixed artboard.
- Figma: a single frame at the chosen size.

## Done when
- The title can be read when the poster is shown at 25% size (a thumbnail test).
- There's one clear focal point, and the eye path is title → when/where → details.
- Nothing is accidentally clipped at the edges. Bleeds are deliberate.
- All text passes the contrast baselines, including text on top of shapes.
- The PNG export (if made) matches the HTML exactly.
