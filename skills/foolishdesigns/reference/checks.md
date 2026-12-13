# Quality checks

foolishdesigns checks its own work. It does not rely on any other skill, plugin or hook to catch problems.

## How to run them
- **Where code can run** (Claude Code, claude.ai with code execution): `python3 <skill dir>/scripts/check.py <file.html> [more .html/.css files]`. It prints FAIL and WARN lines. Fix every FAIL. Fix each WARN, or say in one line why the style needs it.
- **Where code can't run**: go through the list below by hand before handing over.
- **After the script passes**, render and look at the result if you can (see the format file). The script can't see layout, overlap or clipping.

## The checklist

### Fonts
- **Overused defaults**: if the *first* family in any font stack is one of the fonts in `OVERUSED_FONTS` in `scripts/check.py` (Inter, Roboto, Open Sans, Poppins, Montserrat, Lato, Arial, Helvetica, system-ui), replace it with a less common font that fits the style. Good swaps by mood:
  - neutral grotesk: Schibsted Grotesk, Hanken Grotesk, Instrument Sans, Geist
  - geometric: Jost, Outfit, Red Hat Display
  - humanist: Figtree, Manrope, Public Sans
  - serif: Fraunces, Newsreader, Source Serif 4
- **Exception**: keep the font if the style's **Must** rules ask for raw or system type (brutalist, retro-terminal). Say so in one line.
- No more than 2 families, unless the style file says otherwise.

### Colour and contrast
- Body text ≥ 4.5:1 against its actual background. Large text (≥ 24px, or ≥ 19px bold) and UI edges ≥ 3:1.
- Check text on *every* fill it sits on: accent blocks, shapes, images, gradients (use the worst stop).
- No colours hardcoded outside the tokens.

### Accessibility basics
- `<html lang>`, one `h1`, headings in order, landmarks.
- Every `<img>` has `alt` (`alt=""` if decorative). Decorative SVG and ASCII art get `aria-hidden="true"`.
- Interactive elements have a visible `:focus-visible` style.
- Any animation or transition is turned off or reduced under `prefers-reduced-motion: reduce`.

### Composition and design rules
These need eyes, not the script.
- The focal point is where the planned composition puts it (`composition.md`, Verify).
- Spacing comes from one scale, and groups are tighter inside than between (`design-rules.md`).
- The hierarchy still reads in greyscale.

### Content
- No invented specifics the user didn't give (prices, names, dates). Mark placeholders as `[venue]`.
- Dates: the weekday must match the date. `check.py` checks English dates like "Sunday 19 December 2026" or "Fri, Dec 19" (with no year, it assumes the next such date). Check any other format by hand (`date -d 2026-12-19 +%A`). If they don't match, use the date without the weekday and ask the user.

### Ship-ready
- A `<title>`, `<meta name="viewport">` and, for websites, a meta description and Open Graph title/image.
- Every `<img>` has `width`, `height` and real alt text. Images below the first screen use `loading="lazy"`.
- Stock photos have a visible credit, and `assets/CREDITS.md` exists.
- No lorem ipsum. Every remaining `[placeholder]` is listed in the hand-off.
- The page works from a plain file or static host: no build step it hasn't got, no broken asset paths, no console errors.
- The industry's **Must have** content from `reference/industries.md` is present, or marked as a placeholder.

## Other tools' warnings
Other tools on the machine (design linters, hooks) may also flag things. Judge each flag against this skill's style rules and fix it if it's right. **Never** edit another tool's config or add ignore or suppression entries to it. If you disagree with a flag, say why in your reply instead.
