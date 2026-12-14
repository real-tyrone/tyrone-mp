# GD-BAR-001: The Baby Boom

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `BAR-LOC-001`, `BAR-LOC-002`, `BAR-LOC-003`, `BAR-LOC-006`, `TIP-LOC-006`, `DYN-LOC-004`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Show formulas, source values and explanatory prose in the primary breakdown. Mix inactive factors into the active list with red +0 values.

## Golden example

The Baby Boom | 58 / 100 | +62

Primary breakdown:
- Standard of Living +36
- Social Institutions +12
- Radicals -2
- Loyalists +3
- Consumer Culture +8
- Trade Unions +5
- Total +62

Inactive potential: Industrialists +5 (neutral, excluded from total).

Secondary hovers:
- Standard of Living: 18 × 2 = 36.
- Social Institutions: Social Security, Workplace Safety, Education and Health System, three levels each; +1 per level = 12.
- Radicals: 10%; -1 per five percentage points = -2.
- Loyalists: 15%; +1 per five percentage points = +3.
- Consumer Culture: 40; +1 per five points = +8.
- Trade Unions: approval 12, required >10, fixed +5.
- Industrialists: approval 8, required >10, potential +5.

## Acceptance checks

- Keep the primary breakdown compact.
- Expose every non-obvious contribution in a secondary hover.
- Separate inactive factors. Do not count them in the total.
- Use dynamic values, verified concepts and native formatting.
