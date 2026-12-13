---
name: foolishdesigns
description: Design websites, posters, apps, dashboards, social posts or UI in a named style (brutalist, swiss, bauhaus, y2k, cyberpunk...). Use for /foolishdesigns, /poster, /website or "make it look brutalist".
---

# foolishdesigns

Styles: brutalist, swiss, editorial, neo-brutalist, minimal, glass, retro-terminal, y2k, bauhaus, art-deco, memphis, cyberpunk. Formats: website, poster, app, dashboard, social, component. Works for any industry; no API keys needed.

There is one workflow, and it runs from start to finish without stopping unless something essential is missing. The **style** (how it looks) is set in `styles/<name>.md`. The **format** (what is being made) is set in `formats/<name>.md`. Every design uses exactly one format and one or two styles.

## 1. Parse the request

Requests can be commands or plain English. All of these mean the same thing:
- `/foolishdesigns poster bauhaus jazz night at the Blue Room, march 14`
- `/poster bauhaus jazz night at the Blue Room, march 14`
- "make me a bauhaus-style poster for a jazz night at the Blue Room on march 14"

From the request, pull out:
- **Format**: one of the files in `formats/`. Accept synonyms: landing page / site / homepage → website; flyer / gig poster / print → poster; mobile / screen / ios / android → app; admin / analytics → dashboard; instagram / story / banner / thumbnail / og image → social; button / card / navbar / widget → component. If the request names no format, infer it from the subject. If that's still unclear, use website.
- **Style**: one of the files in `styles/`. Never use a hardcoded list. Fuzzy-match names: "brutal" → brutalist, "deco" → art-deco, "crt"/"terminal" → retro-terminal, "glassmorphism" → glass, "80s memphis" → memphis, "neon"/"blade runner-ish" → cyberpunk, "international" → swiss. Two styles joined by `+` make a mix: the first is the base and wins every conflict, and the second adds accents only (colour, one texture, one signature move). If the user says "random", "surprise me" or gives no style, pick one at random and say which.
- **Brief**: what it's for, the content, and any constraints (size, colours, brand colours or a Coolors link, copy, deadline).
- **Industry**: what kind of business or cause this is for. Infer it from the brief ("bake sale" → nonprofit/bakery; "my dental practice" → healthcare).

If the user names no format, no style and no subject (a bare `/foolishdesigns`), list the formats and the styles with each style's one-line `>` summary, then ask.

Read the chosen `formats/<format>.md` and `styles/<style>.md` in full, and the industry's row in `reference/industries.md`, before going further. That row's **Must have** content and compliance flags apply whatever the style.

## 2. Research inspiration

Follow `reference/research.md`. Build queries from the style's **Search queries**, the format and the subject (e.g. `bauhaus jazz poster`). Look at 3–5 strong examples and write down concrete observations with their URLs.

If no web tool is available, skip this step, say "No web access, so I worked from the foolishdesigns notes only", and continue.

**Take ideas, never copy.** Never reuse another site's text, logo, images or exact layout.

## 3. Colours and images

Follow `reference/assets.md`:
- **Palette**: use the user's brand colours or Coolors link if given. Otherwise use the style's own tokens if its Must rules fix the palette. Otherwise run `scripts/palette.py generate` with the industry's seed or mood, compare 3 candidates and pick one. Always give the user the Coolors link.
- **Images**, only if the format, style and industry call for photos: run `scripts/images.py search` with concrete queries and `--preview`, look at the previews, then `use` the best set. Write your own alt text and include the credits.

If the network or scripts aren't available, use the fallbacks at the end of `reference/assets.md`.

## 4. Plan

Read `reference/composition.md` and `reference/design-rules.md`. Choose the composition that best fits this brief, format and style, and build on the design rules. The style's own rules win any conflict. Record the choice in the HTML `<head>`: `<!-- composition: <name>; runner-up <name>; focal x%,y% -->`, and name it in your reply.

Fill in `reference/plan-template.md`, including the format's own plan items, and show the plan in at most about 30 lines.

- If the format, style and brief are all clear: show the plan and build it in the same turn.
- Pause for the user only if something essential is missing (e.g. a poster with no event or subject), or if the user asked to see the plan first.

## 5. Build, check, hand off

Choose the output with `reference/targets.md`, then apply the format's **Build** rules on top.

Check the result yourself. Don't wait for any other tool to catch problems:
1. **Run the self-check** in `reference/checks.md`. Where code can run, that means `python3 scripts/check.py <output files>`; otherwise go through the checklist by hand. The script covers overused fonts, contrast, hardcoded colours, focus, motion, alt text, weekday/date mismatches, the recorded composition and ship-ready basics. Fix every FAIL. Fix each WARN, or say in one line why the style needs it.
2. Check the format's **Done when** list.
3. Check every one of the style's **Must** / **Must not** rules and its **Accessibility traps**.
4. If a headless browser or screenshot tool is available, render the result and look at it, since the script can't see layout, overlap or clipping. Fix what you see, confirm the focal point sits where the chosen composition puts it, then re-run the check.

If another installed tool or hook also flags something, judge it against these rules and fix it if it's right. Never edit that tool's config or add suppressions to it. **Hand-off**: the work is ship-ready only when the self-check passes with no FAIL and the format's Done when list is met. End with:
- the file paths (and the PNG, for fixed-size formats),
- the composition used (its name from `composition.md`), why it beat the runner-up, and where the focal point landed,
- the palette's Coolors link,
- image credits (or where they are shown),
- one line on which inspiration shaped the result,
- every placeholder still to be filled in (`[...]`), and anything you skipped.

## Adding a style or format

- **Style**: copy any file in `styles/`, keep the headings (Philosophy, Must, Must not, Tokens, Layout patterns, Signature moves, Search queries, Accessibility traps) and the one-line `>` summary.
- **Format**: copy any file in `formats/`, keep the headings (Use for, Plan adds, Build, Done when).

In Claude Code, add a matching `~/.claude/commands/<format>.md` if you want the short slash command.
