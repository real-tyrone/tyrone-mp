# GD-EVT-003: The Railway Concessions

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `EVT-LOC-006`, `EVT-LOC-007`, `EVT-LOC-008`, `EVT-LOC-009`, `TIP-LOC-003`, `TIP-LOC-004`, `DYN-LOC-004`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Expected Effects: -£250,000; +5 Industrialists Approval if they are in Government; +20% Railway Throughput if successful; +10% Railway Input Goods Cost if unsuccessful. This action may trigger additional events depending on the outcome of the railway programme.

## Golden example

The Railway Concessions

The extension of the railway network in [Italy country scope] has prompted negotiations between the [Government concept] and prominent financiers associated with the [Industrialists scope]. The proposed concessions would facilitate private investment in [Railways link], although the considerable financial obligations have raised concerns regarding the eventual cost to the public treasury.

Flavor: "The prospectus promises dividends of six per cent. The directors, however, appear considerably more interested in the state's guarantees than in the railway itself."

Option: Grant the concessions.
Hover: -£250,000. If Industrialists are in Government, Industrialists +5 Approval; otherwise omit this line. Native random outcome list: 70% The Expansion of the Railway Network; 30% The Railway Companies in Distress.
Secondary event previews: success +20% Railway Throughput for 5 years; distress +10% Railway Input Goods Cost for 3 years.
Option: The treasury shall assume no such obligations.
Hover: Industrialists -5 Approval.

## Acceptance checks

- Show guaranteed effects and active conditional effects only.
- Preserve native random_list probabilities. Do not duplicate calculations.
- Preview later events where supported and maintainable. Distinguish possibilities from guaranteed effects.
- Hide internal flags. Preserve native scope grouping.
