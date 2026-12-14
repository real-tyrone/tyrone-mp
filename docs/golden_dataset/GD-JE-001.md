# GD-JE-001: The German Question

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `JE-LOC-001`, `JE-LOC-002`, `JE-LOC-003`, `JE-LOC-004`, `JE-LOC-005`

## Source

Tyrone main at e4ab23b3e81f6625b736f0a679036e295f38482b; localization/english/tyr_german_ambition_l_english.yml; je_tyr_german_question_reason; blob aa3417ff2769e8e9e7acec7927fec8ca81509ab0. Approved rewrite, not committed.

## Negative example

Austria and the North German Federation must compete for control over Germany. Launch the Leadership War to determine which country will unify the German states. If Austria refuses to accept defeat, the Final German War will become available. Complete the required objectives and enforce the appropriate War Goal to resolve the Journal Entry.

## Golden example

The question of **German leadership** has become inseparable from the future of the Habsburg monarchy. [Austria scope] seeks to preserve the eastern crowns within its [Market concept] while consolidating its influence over southern Germany. The [North German Federation scope], meanwhile, has rallied the northern states around its own government.

Neither court is prepared to recognize the supremacy of the other. A settlement imposed upon Vienna may yet turn a dispute over German leadership into a struggle for the **survival of the Habsburg monarchy itself**.

## Acceptance checks

- Describe the historical dispute. Let the player infer the objective.
- Use dynamic country scopes and a relevant Market concept.
- Do not repeat the objective checklist or promise a future outcome.

## Notes

Original: [SCOPE.sCountry('tyr_ga_austria').GetName] has turned its attention towards Germany, preserving the eastern crowns within its market while drawing the southern states into a single government. [SCOPE.sCountry('tyr_ga_north').GetName] gathers the northern states under its own leadership. Neither court will concede the right to speak for Germany.\n\nA first war will decide the leadership of the German states. If Vienna refuses a northern victory, a second war will decide the future of the Habsburg monarchy itself.
