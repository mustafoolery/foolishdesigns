# Dashboard

## Use for
Analytics views, admin panels, monitoring screens, internal tools: dense, data-first layouts.

## Plan adds
- **Questions**: the 3–5 questions the dashboard answers, in priority order. The layout follows that order.
- **Widgets**: for each question, the right form: KPI tile, line, bar, table or list.
- **Data**: real data if the user gives it. Otherwise, clearly fake but plausible sample data, labeled "sample".

## Build
- If a dataviz skill is available, read it before drawing charts.
- Chart colours come from the style's tokens, but every series must still be easy to tell apart and pass ≥ 3:1 against the background.
- Use plain SVG/CSS or the project's chart library. Don't add a chart dependency for 1–2 charts.
- Use tabular numbers for all figures. Right-align numbers in tables.
- Layout: KPIs on top, the main chart next, detail tables below. Collapse to one column on mobile.
- Expressive styles (y2k, memphis, cyberpunk) belong in the chrome (header, frames, accents), never in the data itself. Distorted or decorated data is a bug.

## Done when
- The top question is answered in the first screen without scrolling.
- Every chart has a title, axis or unit labels, and a text alternative (a caption or a table).
- Series are distinguishable without colour alone (labels, patterns or direct labels).
- The style is obvious, and the data is still undistorted.
