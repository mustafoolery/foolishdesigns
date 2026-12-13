# Editorial

> Magazine on screen: serif-led typography, generous measure, art-directed rhythm, story first.

## Philosophy
Editorial design borrows from print magazines and newspapers: The New Yorker, Kinfolk, long-read features. It reads like a publication. Typography is the art direction, and pacing is everything: big openers, quiet columns, pull quotes and full-bleed images that change the rhythm. It respects the reader's time and attention: comfortable measure, clear hierarchy, no clutter.

## Must
- Use a serif for display and/or body, paired with a restrained sans for labels and UI.
- Keep a comfortable reading measure (60–75ch) with generous leading (1.5–1.7).
- Use clear editorial hierarchy: kicker/section label → headline → dek (standfirst) → byline → body.
- Give the page rhythm: vary section widths (narrow text, wide image, full-bleed break).
- Use print details: drop caps, small caps, real quotes (“ ”), em dashes, hanging punctuation where possible.
- Use a warm, paper-like palette.

## Must not
- No dense card grids that look like a SaaS dashboard.
- No more than 2 type families.
- No loud UI chrome: buttons, badges and icons stay quiet and small.
- No fully justified text without `hyphens: auto` (it leaves rivers).

## Tokens
```css
:root {
  --bg: #faf7f2;
  --fg: #1c1a17;
  --muted: #6b645a;        /* captions, bylines: about 5.5:1 on --bg */
  --accent: #9b2c1f;       /* oxblood for kickers, links */
  --rule: #d9d2c5;
  --font-display: "Fraunces", "Playfair Display", Georgia, serif;
  --font-body: "Source Serif 4", Georgia, "Times New Roman", serif;
  --font-ui: "Instrument Sans", system-ui, sans-serif;
  --step--1: 0.8125rem; --step-0: 1.125rem; --step-1: 1.375rem; --step-2: 2rem; --step-3: 3.25rem; --step-4: clamp(3rem, 7vw, 6rem);
  --leading-body: 1.65; --leading-display: 1.05;
  --measure: 68ch;
  --space: 8px;            /* 8 16 24 40 64 104 */
  --radius: 2px;
  --shadow: none;
  --motion: 300ms ease;    /* gentle fades on scroll only */
}
```

## Layout patterns
- **Feature opener**: a full-viewport image or color field with the headline overlaid or set beside it, a dek in italic, and a byline in small caps sans.
- **Reading column**: a single centered column at --measure. Images break out to wide (about 90ch) or full-bleed.
- **Pull quote break**: a large italic serif quote spanning the wide width, with thin rules above and below.
- **Front page / contents**: an asymmetric grid of stories at mixed sizes (one lead, 2–3 secondary, a list of briefs), separated by hairline rules rather than cards.

## Signature moves
- A drop cap on the first paragraph: `::first-letter` spanning 3 lines.
- Kicker labels in small caps sans with letter-spacing, in --accent.
- Captions in a small sans with a thin rule above them.
- Section-ending marks (■ or ❧) at the end of articles.

## Search queries
- `editorial web design magazine layout <subject>`
- `long read feature website design`
- `serif typography website inspiration <subject>`
- Galleries: typewolf.com, siteinspire.com (tag: editorial / magazine), fontsinuse.com (web), the-brandidentity.com

## Accessibility traps
- Text over images in the opener: add a scrim or set the type beside the image, and check contrast at every breakpoint.
- Light serif body on cream at small sizes: 18px minimum body, regular weight.
- Drop caps and pull quotes repeat or decorate text. Mark the decoration with `aria-hidden` if it's duplicated.
- Italic display serifs can blur at small sizes. Keep italic for 20px and above.
