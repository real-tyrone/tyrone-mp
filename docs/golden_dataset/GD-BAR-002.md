# GD-BAR-002: Scaled modifiers

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `BAR-LOC-002`, `BAR-LOC-004`, `BAR-LOC-006`, `TIP-LOC-006`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Place current and maximum scaled modifier effects beneath each bar. Repeat the same effects in an additional hover and the native modifier display.

## Golden example

Mass Purchasing Power | 60 / 100 | +2.35
Primary breakdown: Average Wages +1.25; Consumer Infrastructure +2.00; Unemployment -0.65; Authority Deficit -0.25.
Consumer Infrastructure secondary hover: 40 eligible levels × 0.05 = +2.00.

Separate native JE modifier: Mass Purchasing Power.
Modifier hover at progress 60: +30% Dependents Income; +15% Furniture Demand.
Illustrative scaling for the review simulation only: progress × 0.5 percentage points and progress × 0.25 percentage points respectively. Do not expose these scaling formulas in the bar or modifier tooltip.

## Acceptance checks

- Use the native JE modifier display. Keep modifier effects separate from bar factors.
- Do not show maximum effects, extra effect previews or scaling formulas.
- Use GD-INF-001 Revision 1 for the other factor hovers.
