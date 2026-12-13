# Website

## Use for
Landing pages, homepages, portfolios, product and event sites, blogs: responsive pages you scroll.

## Plan adds
- **Page goal**: the one action or impression the page exists for.
- **Section list**, top to bottom, each with the style layout pattern it uses (aim for 4–7 sections).
- **Breakpoints**: how the grid changes at ≤640, ≤1024 and >1024px.
- **Navigation**: what is in it and how it collapses on mobile.

## Build
- Follow `reference/targets.md`: the project's stack if there is one, otherwise a single `index.html`.
- Build mobile-first and responsive. There must be no horizontal scroll at 360px.
- Use semantic landmarks (`header`, `nav`, `main`, `footer`), one `h1`, and headings in order.
- Interactions use hover plus a keyboard-equivalent focus state. The mobile nav works by keyboard and is announced (`aria-expanded`).
- Write real placeholder copy that fits the brief, not lorem ipsum.

## Done when
- It looks right at 360, 768 and 1440px wide.
- The hero states what it is and what to do next within one screen.
- Every style rule and the accessibility baselines pass.
- It has no console errors and no broken links or assets.
