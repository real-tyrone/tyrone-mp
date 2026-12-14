# GD-DYN-002: Balance synchronization

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `DYN-LOC-003`, `DYN-LOC-004`, `DYN-LOC-005`, `TIP-LOC-002`, `TIP-LOC-005`, `TIP-LOC-006`, `VAN-LOC-005`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Hardcode 20% Clout, +10 Consumer Culture, 0.05 per Steel Mills level and cap 25 into the text while scripting uses independent values.

## Golden example

Expand Domestic Manufacturing
- [Industrialists scope] have at least {required_clout}% [Clout concept]. (Currently: {actual_clout}%)
- +{culture_bonus} [Consumer Culture concept]
- Gain {coefficient} [Industrial Development concept] per [Steel Mills link] level, up to {cap}.

Review defaults: required Clout 20%, actual 25%, culture bonus 10, coefficient 0.05, cap 25, levels 300. Internal result min(300 × 0.05, 25) = 15. Do not show this calculated result separately in the action tooltip.

Use a shared script value or supported data path for every parameter. Review changes in bonus, threshold, coefficient, cap and current values.

## Acceptance checks

- Expose fixed and variable mechanical numbers dynamically.
- Use one source of truth for execution and display.
- Show calculated action formulas and limits, not a separate result. Preserve native effect output.
- Use verified access at tooltip evaluation time. Avoid unnecessary persistent variables.
