# GD-TIP-001: Custom trigger and effect formatting

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `TIP-LOC-001`, `TIP-LOC-002`, `TIP-LOC-003`, `TIP-LOC-005`, `DYN-LOC-004`, `INF-LOC-001`, `INF-LOC-004`, `VAN-LOC-001`, `VAN-LOC-002`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Requirements: sufficient household prosperity; developed consumer culture. Positive Effects: Increases Consumer Culture by 10 points; increases demand for furniture and clothes by 15%; reduces radicalism by 10%. Negative Effects: reduces Authority by 100; decreases Industrialists Approval by 5. Ensure your population is sufficiently prosperous.

## Golden example

Establish National Retail Networks. Available when both requirements are met.
- Failed: At least 60% of the population lives in [States concept] with a [Standard of Living concept] above 15. (Currently: 48%)
- Fulfilled: [Consumer Culture concept] is at least 40. (Currently: 42)
- [Authority icon] -100 [Authority concept] (red)
- +10 [Consumer Culture concept] (green)
- [Furniture icon] +15% [Furniture link] Demand (green)
- [Clothes icon] +15% [Clothes link] Demand (green)
- -10% Radicals from Political Movements (green)
- [Industrialists scope]: -5 Approval (red)

Review inputs: eligible population 0-100%, Consumer Culture 0-100. Update trigger status and button availability with actual values.
Semantic colors: +15% Manufacturing Throughput green; -10% Mortality green; +15% Mortality red; -10% Manufacturing Throughput red; zero contribution neutral.

## Acceptance checks

- Use native trigger and effect output when available.
- Show explicit conditions and dynamic current values. Verify population weighting.
- Place numbers before effect names. Preserve execution order and scope grouping.
- Use semantic colors, not mathematical signs.
- Do not add arbitrary headings or filler.
