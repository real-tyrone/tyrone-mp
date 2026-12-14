# GD-DYN-001: Dynamic scopes and narrative fallbacks

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `DYN-LOC-001`, `DYN-LOC-002`, `DYN-LOC-003`, `EVT-LOC-006`, `VAN-LOC-003`, `VAN-LOC-004`, `VAN-LOC-005`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Otto von Bismarck has submitted a programme of industrial reform to the German parliament in Berlin. The proposed measures would strengthen cooperation between the government and industrial enterprises.

Alternative negative: dynamic character getter without a valid fallback, displaying an invalid scope.

## Golden example

The National Industrial Programme

[Valid character scope OR The Government concept] has submitted a programme of industrial reform to the [legislative institution] in [capital]. The proposed measures concern the allocation of [Investment concept] and the modernization of industrial [Buildings concept] throughout [country scope with flag], where **industrial competitiveness** has become a matter of national policy.

Flavor: "The estimates have been circulated among the delegates. Several objections concern the appropriation of public funds rather than the programme itself."
Option: Adopt the proposed programme. Hover: Gain [The National Industrial Programme modifier] for 5 years. Modifier hover: +15% Manufacturing Industries Throughput; +10% Infrastructure.

Review states: Germany/Berlin/Bismarck; Italy/Rome/Giolitti; France/Paris/Jules Ferry; institution parliament, congress of workers' councils, or state council; character valid or unavailable.

## Acceptance checks

- Reuse one narrative structure. Use dynamic country, capital, character and institution.
- Use a grammatically valid institutional fallback only if it remains true.
- Guarantee the institution and other facts through the script. Do not assume character office or historical timing.
- Reuse verified custom localization functions.
