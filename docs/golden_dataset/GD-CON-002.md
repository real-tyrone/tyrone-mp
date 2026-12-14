# GD-CON-002: Concept necessity and reuse

Owner decision: golden. Revision: 0.

Technical status: pending target-version validation.

Rules: `CON-LOC-001`, `CON-LOC-002`, `CON-LOC-003`, `CON-LOC-004`, `DYN-LOC-003`, `VAN-LOC-004`, `BTN-LOC-005`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Create custom concepts for National Unemployment, Average National Wages, Active Steel Mills, Industrial Coordination and Shared Policy Cooldown. Put the remaining cooldown directly in the GUI.

## Golden example

Industrial Modernization:
- Unemployment 7.5%: use equivalent vanilla reference.
- Average Wages £12.40: use equivalent vanilla Wages reference.
- Steel Mills 240: native building link. Numerical hover: total 300, eligible 240, +0.05 per level, Industrial Coordination +12.
- Industrial Coordination 42/100, drift +2.35: new custom concept if it has substantive mechanics. Definition: Industrial Coordination represents the integration of industrial establishments into a coordinated system of production. It is developed through investment in industrial [Buildings concept] and the adoption of industrial policies. Higher Industrial Coordination improves the efficiency of domestic manufacturing.
- Establish Industrial Partnerships: disabled button. Hover: failed [Shared Policy Cooldown] has expired; remaining 14 months; +10 Industrial Coordination. Reuse GD-BTN-002 concept.

New concepts required: one, assuming the equivalent native references and shared concept exist.

## Acceptance checks

- Search existing concepts first. Create a concept only when the mechanic needs an explanation.
- Use a numerical breakdown instead of a new concept for a simple value.
- Do not create a duplicate shared concept.
- Keep cooldown duration in the action hover.
