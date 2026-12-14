# GD-VAN-001: Native formatting and terminology

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `VAN-LOC-001`, `VAN-LOC-002`, `VAN-LOC-003`, `VAN-LOC-004`, `VAN-LOC-005`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

The Government of Italy seeks to IMPROVE its administrative efficiency by increasing bureaucracy and introducing new regulations to overcome administrative difficulties. Apply arbitrary green and red colors to the prose. Use decorative emoji, HTML bold, hardcoded Italy/Rome and duplicated Authority label. Color every plus green and every minus red.

## Golden example

The Administrative Reform

The expansion of public administration throughout [Italy country scope] has exposed the inadequacies of its existing institutions. The [Government concept] has undertaken a programme of **administrative centralization**, accompanied by the expansion of [Government Administration building link] in the provincial capitals to meet the growing demands upon the national [Bureaucracy icon and concept].

Effects: +100 Bureaucracy (green, native icon/concept); -10% Government Expenses (green); +10% Radicals from Political Movements (red); [Intelligentsia scope/icon] +5 Approval (green).

Use exact native terminology when the meaning matches: Clout, Standard of Living, Wages, Throughput, Bureaucracy, Loyalists, Radicals, Construction. Do not equate public happiness with SOL or all unhappy citizens with Radicals outside the exact mechanical context.

Candidate localization fragments (verify caller and target version before use):
- tyr_administrative_reform_country: "[ROOT.GetCountry.GetName]"
- tyr_administrative_reform_capital: "[ROOT.GetCountry.GetCapital.GetCityHubName]"
- tyr_administrative_reform_authority: "$country_authority_mult$"
Reported reference: country_authority_mult:2 "@aut![Nbsp][concept_authority]". Use only if this exact mechanical label is appropriate and present in the target files.

## Acceptance checks

- Use verified native keys, concepts, icons, formatters and getter patterns.
- Use selective narrative emphasis. Do not use arbitrary colors or decorative icons.
- Search Pattern Library, target vanilla, existing Tyrone, and reliable external sources in order. Verify the pattern or report the limitation.
- Do not invent syntax. Do not use em dash in new authored localization.

## Notes

The two getters were observed in Tyrone localization. Authority key pattern was reported in the review from a public reference but its exact source URL is not preserved here. Reverify directly in target vanilla. The snippets are not ready-to-copy validated code.
