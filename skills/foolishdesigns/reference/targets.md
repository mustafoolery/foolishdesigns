# Output targets

Work out the target; ask only if it is truly unclear. Go through the list top to bottom and take the first match. An explicit request from the user ("in Figma", "as React", "single html file") always wins.

## 1. User mentions Figma, and Figma MCP tools exist (`use_figma`, `generate_figma_design`, `create_new_file`)
- Follow the Figma MCP's server instructions: `create_session` before any file tool, and load the `/figma-use` skill (fallback `skill://figma/figma-use/SKILL.md`) before calling `use_figma`.
- Make the style tokens into Figma variables (color, number for spacing and radius) and text styles first. Then build the frames with auto layout using those variables.
- If you have already built HTML, `generate_figma_design` / `html_to_figma` can bring it into Figma.
- Check with `get_screenshot` against the style's rules.

## 2. User mentions Framer, and Framer MCP tools exist (`open_project`)
- Call `open_project` and follow the project instructions it returns. Those override this file.
- Map the tokens to Framer color and text styles before you build any sections.

## 3. Claude Code inside an existing project (package.json, framework config, or existing UI code)
- Use the project's stack: its framework, its styling (Tailwind, CSS modules, styled-components…), and its existing components.
- Put tokens where the project keeps theme values: Tailwind config, a CSS variables file, a theme object. Don't add a parallel system.
- Don't add new dependencies for a font or an effect. Use a CSS or font-face link.
- Run the project's dev server or build if one exists, and check the result in the browser if a browser tool is available.

## 4. Claude Code with no project
- Write one self-contained `index.html`: inline `<style>`, CSS variables for every token, and no build step. Google Fonts via `<link>` is fine.
- Put it in the current directory unless told otherwise. Tell the user the full path.

## 5. claude.ai / Claude Design
- Produce an HTML artifact, or a React artifact if the request needs interactive state.
- Put tokens as CSS variables in `:root` (or a tokens object in React), so later edits stay on-style.

## 6. claude-artifacts MCP present (`publish_version`, `guide`)
- After building the HTML (target 3 or 4), offer to publish it so the user gets a private, shareable link. Call that server's `guide` first, as its instructions require.

## Shared build rules for every target
- **Render and look, every format.** To find a headless Chromium, check PATH (`chrome-headless-shell`, `chromium`, `chromium-browser`, `google-chrome`) and Playwright's cache: `ls ~/.cache/ms-playwright/*/chrome-*/chrome*` (Linux) or `~/Library/Caches/ms-playwright` (macOS). Screenshot with `--headless --hide-scrollbars --virtual-time-budget=5000 --window-size=W,H --screenshot=<abs path>.png file://<abs path>`. Websites and apps: render at 390 and 1440 wide. Fixed-size formats: render at the artboard size. Read the PNGs and look for overlaps, clipping, text over busy areas and anything awkward, then fix and render again. If no browser exists, say so in the hand-off.
- Every color, size and font comes from a token. No magic numbers in components.
- Use semantic HTML: `header`, `nav`, `main`, `section`, `footer`, real `button` and `a` elements.
- Images: use neutral placeholders (solid blocks, SVG patterns, or `https://picsum.photos` only if the user is fine with that). Never use assets from inspiration sites.
- Copy: write realistic placeholder copy that fits the brief. No lorem ipsum unless the user asks for it.
