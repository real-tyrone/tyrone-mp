# GD-INF-001: Complete journal entry layout

Owner decision: golden. Revision: 1.

Technical status: pending target-version validation.

Rules: `INF-LOC-001`, `INF-LOC-002`, `INF-LOC-003`, `INF-LOC-004`, `BAR-LOC-001`, `BAR-LOC-002`, `BAR-LOC-004`, `BTN-LOC-003`, `BTN-LOC-004`, `BTN-LOC-005`, `CON-LOC-004`

## Source

Illustrative review example. No target-version implementation or runtime rendering verified.

## Negative example

Mass Consumption GUI with custom Economic Overview, Progression Mechanics, Infrastructure Development, Available Economic Policies and Active Modifiers headings; instructional paragraphs; bar descriptions; current and maximum scaled effects; button effects and insufficient Clout labels on their faces. Initial golden candidate also left non-obvious factors without calculation hovers.

## Golden example

Mass Consumption

The expansion of industrial production and the transformation of household expenditure have established the foundations of an economy increasingly dependent upon **domestic consumption**.

Visible GUI: Unemployment 7.5%; Average Wages £12.50; Mass Purchasing Power 64/100 (+2.35); Consumer Culture 42/100 (+1.80 at SOL 18); Consumer Infrastructure 40 (concept link); four image/icon buttons; separate native scaled modifiers.

Mass Purchasing Power primary breakdown:
- Average Wages +1.25
- Consumer Infrastructure +2.00
- Unemployment -0.65
- Authority Deficit -0.25
- Total +2.35

Consumer Culture primary breakdown:
- Standard of Living +1.50
- Consumer Infrastructure +2.00
- Radicals -1.70
- Total +1.80

Secondary factor hovers (all six non-obvious factors, with current values, coefficients, thresholds, limits where applicable and result):
- Average Wages: £12.50 × 0.10 = +1.25.
- Consumer Infrastructure: 40 eligible levels × 0.05, cap +75, contribution +2.00.
- Unemployment: 7.5%, threshold 1%, (7.5 - 1) × -0.10 = -0.65.
- Authority Deficit: balance -50, 50 × -0.005 = -0.25.
- Standard of Living: 18, baseline 15, (18 - 15) × 0.50 = +1.50.
- Radicals: 17%, 17 × -0.10 = -1.70.

Actions and hovers (20% Clout required): Promote Consumer Cooperatives (Trade Unions 24%, +10 Consumer Culture); Expand Retail Networks (Industrialists 16%, +10 Mass Purchasing Power); Encourage Household Investment (Petite Bourgeoisie 23%, +5 Consumer Culture); Promote Domestic Manufacturing (Industrialists 16%, +5 Mass Purchasing Power). Display disabled actions without effects or unmet-condition labels on their faces.

Separate native modifiers: Mass Purchasing Power (+32% Dependents Income); Consumer Culture (+21% Furniture Demand, +21% Clothes Demand).

## Acceptance checks

- Place historical narrative in description, not mechanics.
- Keep surface minimal. Preserve access to all information.
- Make every non-obvious factor hoverable. Explain why the specific contribution occurs. A concept definition is not a calculation.
- Show primary factor names and effective contributions only. Show source values, formula, coefficients, thresholds, caps/floors and result in secondary hovers.
- Use the native modifier display. No maximum effect preview or extra headings.
- Use GD-CON-001 for the complete Consumer Infrastructure concept and numeric hover; preserve approved interactive links.

## Notes

Revision 1 strengthens BAR-LOC-002. The numerical formulas are demonstration formulas, not the current mod balance. The example uses SOL 15-35 in the slider; behavior below baseline is not specified. The consolidated text retains earlier approved native links and numerical hovers that were simplified in the revision preview.
