# Component

## Use for
Single UI pieces: button sets, cards, navbars, forms, pricing tables, modals, a small component library in one style.

## Plan adds
- **Components**: the list, and the variants and sizes of each.
- **States**: default, hover, focus-visible, active, disabled, plus loading or error where they apply.
- **API**: the props or classes, if the component goes into a codebase.

## Build
- In an existing project: build it in the project's component pattern and file layout, with tokens in its theme.
- With no project: one `components.html` specimen sheet. Each component sits in a labeled section with every state shown side by side (force them with classes like `.is-hover`, `.is-focus`).
- Every visual value comes from a token, so the component can be re-themed into another foolishdesigns style by swapping `:root`.

## Done when
- Every state is visible on the specimen sheet and works for real with mouse and keyboard.
- Focus states are clearly visible and stay on-style.
- There are no hardcoded colours or sizes outside the tokens.
