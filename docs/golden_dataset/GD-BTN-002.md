# GD-BTN-002: Shared policy cooldown

Owner decision: golden. Revision: 2.

Technical status: pending target-version validation.

Rules: `BTN-LOC-004`, `BTN-LOC-005`, `CON-LOC-001`, `CON-LOC-004`, `DYN-LOC-004`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Display all chancellor policies together, including mutually exclusive paths. Display the shared cooldown on the button face or in an extra GUI label. Do not show the actual remaining duration in the tooltip.

## Golden example

Show only the active chancellor path:
- Bismarck: Establish Protective Tariffs (+15% Tariff Revenue, +5 Industrialists Approval); Expand State Railways (+10% Railway Throughput, -£250,000).
- Caprivi: Negotiate Commercial Treaties (+15% Trade Advantage, +5 Industrialists Approval); Encourage Export Industries (+10% Manufacturing Throughput, -£250,000).

At 14 months remaining: show current-path buttons disabled. In the button hover only, display failed: [Shared Policy Cooldown concept] has expired. [Clock icon] Cooldown remaining: 14 months. Display the applicable effects. At zero months, show fulfilled requirement and omit the remaining-duration line.

Shared Policy Cooldown concept (proposed concept_tyr_shared_policy_cooldown):
A Shared Policy Cooldown is a period of time during which a group of related actions cannot be used. Enacting any action within the group starts a cooldown for **all actions in that group**. Changing the available policies does not reset the cooldown if they belong to the same group.

## Acceptance checks

- Keep remaining time in the button hover or Desc only. Never put it on the button surface or separate GUI label.
- Link the shared concept wherever relevant. Reuse it across features.
- Omit expired timer. Expose actual remaining time dynamically.
- Guarantee the policy-change behavior described by the concept in script.

## Notes

Revision 1 overrides Grill Me Q20 for shared/custom cooldown placement. Revision 2 adds the reusable concept. Native individual cooldown behavior remains unchanged.
