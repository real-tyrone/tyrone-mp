# Event creation guide

Status: consolidated. Apply to new and changed events.

## 1. Establish the event contract (required)

Identify the recipient, entry points, trigger, scope, timing, options and effects. Identify the default outcome and the conditions for each option. Inspect similar vanilla events in the installed game. Preserve existing event IDs, namespaces and option keys when you edit a chain.

Use `events/tyrone_<nation>.txt`, `events/tyrone_<major_entry>.txt` or `events/00_tyrone_generic.txt` for custom events, as applicable. Read `.codex/conventions.md` for mixed files and vanilla overrides. Do not add database entry mode directives to events. Do not rename a legacy namespace because it differs from a new convention.

## 2. Write the script

Use a verified vanilla event of the same type as the reference. Copy only the structure necessary for the new event. Check the trigger path and the scope passed by the caller. Check how the event becomes reachable. Do not add `is_triggered_only` from another Paradox game without evidence of support in Victoria 3.

Check that every eligible recipient has at least one valid option. Prefer one unconditional default option if that design is applicable and the vanilla reference supports it. If the task requires a conditional default, verify the engine behavior before you claim it works. Keep player consent and approved AI behavior intact.

## 3. Event localization rules

### EVT-LOC-001: Description and flavor (required)

Write the description in a historical-academic register. Write distinct immersive flavor for every event, including minor events. Do not omit flavor to save tokens. Do not repeat the description. Check all facts against the trigger and caller guarantees.

### EVT-LOC-002: Flavor variation (required)

Vary narrative forms. Use concrete scenes, dialogue, documents, newspapers, petitions or individual and social perspectives when appropriate. Review nearby events to avoid repetitive templates. Do not invent historical quotations or attribute fictional speech as authentic.

### EVT-LOC-003: Titles (default)

Use a historical-descriptive title by default. Use institutional, journalistic or situational titles when they fit the event. Do not repeat generic dramatic titles.

### EVT-LOC-004: Options (required)

Use an explicit action for a decision. Use a political position for a political choice. Use a short reaction for an informative or single-option event. Do not put mechanical effect values in option names.

### EVT-LOC-005: Text length (guidance)

Aim for 40-60 words in a medium event description and approximately 20 words in flavor. Use short option sentences. Do not pad the text. Do not apply these targets as lint limits.

### EVT-LOC-006: Narrative links (required)

Actively identify natural opportunities for relevant game concept and dynamic scope links in descriptions. Use dynamic country and capital references when appropriate. Do not add links merely to meet a target count. See [GD-EVT-002 Revision 1](../golden_dataset/GD-EVT-002.md). Do not add interactive links to flavor. Use dynamic plain names in flavor when necessary for factual accuracy. Check scope validity and fallbacks (DYN-LOC-002).

### EVT-LOC-007: Conditional effects (required)

Show effects from the currently active conditional branches only. Use native effect output. Do not display inactive branches or technical flags. Verify that the preview matches execution for the current context.

### EVT-LOC-008: Random outcomes (required)

Use the native random-list probability and effect preview where supported. Do not recalculate probabilities in custom text. Do not duplicate the native output. Hide a random outcome only when the design explicitly requires it.

### EVT-LOC-009: Event chain previews (required)

For complex chains, provide a full relevant outcome preview if the implementation is verified and maintainable. Distinguish guaranteed and possible outcomes. Reuse existing effect sources. Do not duplicate balance data. Use the native preview for simple events or when an extended preview is not maintainable. Report any material preview limitation.

## 4. Event assets

Find existing period-appropriate assets in vanilla and the mod. Check the actual image, not only its filename, if the asset is available. Match the event's country, era and content. Do not use an image that contradicts a possible recipient. Check the asset path, type and framing. Report any visual check that you cannot perform.

## 5. Narrative example (illustrative)

Title: The Provincial Petition

Description: Representatives of the provincial councils have submitted a petition for greater control over local revenues. Their proposal places the administration of provincial expenditure at the centre of a dispute with the treasury, whose officials consider the existing distribution of fiscal authority necessary for the maintenance of public finances.

Flavor: The delegation waited outside the ministry while clerks carried copies of the petition to the offices of the treasury.

Option A: Let the councils administer their own revenues.

Option B: The treasury must retain its authority.

The example assumes the script guarantees the relevant councils, petition and institutional context. The flavor is illustrative fiction. No effect or balance value is approved by this example.

## 6. Validation

Trace each caller and recipient. Check all option conditions and localization keys. Check image and sound references. Check the default outcome. Check the effects from all relevant scopes. Distinguish static checks from game tests. Do not introduce unrelated event changes.
