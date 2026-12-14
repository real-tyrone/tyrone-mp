# GD-MOD-001: Historical modifier naming

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `MOD-LOC-001`, `MOD-LOC-002`, `MOD-LOC-003`, `VAN-LOC-001`, `VAN-LOC-003`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Increased Industrial Output; Reduced Worker Productivity; Increased Birth Rate; Increased Italian Migration Attraction; Industrialist Tax Bonus; Increased Mining Output and Mortality.

## Golden example

- The Industrial Expansion Programme (factory theme, 10 years): +15% Manufacturing Industries Throughput; +10% Infrastructure.
- Industrial Unrest (labour theme, 2 years): -10% Manufacturing Industries Throughput; +15% Radicals from Standard of Living Decreases.
- The Post-War Baby Boom (population theme, 10 years): +10% Birth Rate.
- The Return of the Emigrants (migration theme, 5 years): +25% Migration Attraction.
- Fiscal Concessions to Industry (tax theme, 5 years): -10% Dividend Taxes; +10% Investment Pool Contribution Efficiency.
- The Relaxation of Mining Regulations (mining theme, 5 years): +10% Coal Output; +10% Iron Output; +15% Mortality in Mines.

Event option: Grant the requested exemptions. Hover: Gain [The Relaxation of Mining Regulations] for 5 years; Trade Unions -10 Approval. Modifier effects appear in its native hover.

## Acceptance checks

- Name the historical origin, not numerical effects.
- Use verified thematic vanilla assets. Select appropriate positive, negative or neutral variants if available.
- Use native modifier names, durations and effects without separate description.
- Do not treat example effect values as balance decisions.
