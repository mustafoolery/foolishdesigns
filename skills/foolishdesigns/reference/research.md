# Research: finding inspiration

The aim is a few **specific, transferable observations**. A link dump is not useful.

## Tools, in order of preference
1. **Web search** (WebSearch in Claude Code, web search on claude.ai). Use it to find candidate examples.
2. **Page fetch** (WebFetch / the web-fetch agent / fetch on claude.ai). Use it to read a page's structure, its CSS hints and its copy tone.
3. **Browser with screenshots** (Claude in Chrome, the built-in browser, computer use), if available. Use it to look at the 2–3 best examples. Visual details such as spacing, rhythm and color ratios rarely come through in fetched text.
4. **Figma MCP**: only if the user points you to Figma files or community files.

If none of these tools exist, skip research and say so.

## Steps
1. Build 2–4 queries. Pair the style's seed queries with the subject, e.g. `brutalist website coffee shop`, `swiss grid poster music festival`, `site:brutalistwebsites.com portfolio`.
2. Prefer curated galleries and real live sites over listicles and AI-generated mood boards.
3. Pick 3–5 examples that are **good** and **close to the request**: the same kind of thing (landing page, dashboard, poster) or the same industry.
4. For each example, write down 1–3 observations under these headings:
   - **Grid / layout**: column count, asymmetry, how the hero is built, density.
   - **Type**: the font families or their category, the scale contrast, case, tracking.
   - **Color**: the palette and the rough ratio (e.g. "90% off-white, 8% black, 2% signal red").
   - **Detail**: borders, shadows, textures, cursor or hover tricks, motion.
5. Keep the notes in this form, then use them in the plan:
   ```
   - example.com: 12-col grid, hero headline spans 9 cols at 14vw, nav is a single row of raw underlined links
   ```

## Limits
- Spend about 5 minutes or 10 tool calls at most. Research supports the build; it is not the deliverable.
- Never hotlink or reuse images, logos or copy. Use placeholders or generated or neutral assets.
- Don't present one site's layout as the design. Combine at least two sources with the style file.
