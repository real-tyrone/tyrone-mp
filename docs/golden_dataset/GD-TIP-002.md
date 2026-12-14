# GD-TIP-002: Multiple scope effects

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `JE-LOC-006`, `TIP-LOC-003`, `TIP-LOC-004`, `DYN-LOC-004`, `INF-LOC-004`, `VAN-LOC-005`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Repeat the complete Industrial Development modifier effect list under every State, or replace it with All eligible States receive industrial development bonuses.

## Golden example

Establish the Industrial Development Programme. Cost -£250,000.

Short list (3): Piedmont, Lombardy, Venetia. Each State has a native line: Gain [Industrial Development modifier] for 5 years.
Large set (8): [8 States link] gain [Industrial Development modifier] for 5 years. Scope hover lists Piedmont, Lombardy, Venetia, Tuscany, Lazio, Campania, Sicily, Sardinia.
Modifier hover: +15% Manufacturing Industries Throughput; +10% Infrastructure.

Review uses a hypothetical set of Italian States. The scope selection is not the actual Mezzogiorno eligibility logic.

## Acceptance checks

- Preserve native iterator and filter patterns. Custom grouping is a rare exception.
- Display individual scopes for short sets of up to four. Group large sets only for identical effects.
- Expose the affected scope count, list, duration and native modifier hover.
- Use the same selection logic for execution and display. Preserve differing effects.
