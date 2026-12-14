# Localization style guide

Status: consolidated. Apply to new and changed localization in the task scope.

## Required procedure

1. Find the script object and display context.
2. Read related text in the feature.
3. Find the same text type in the target vanilla version.
4. Check facts against all relevant script paths.
5. Write text for the intended purpose.
6. Apply the specific rules in [Journal entries](journal_entry_guide.md), [Events](event_creation_guide.md) and [Tooltips](tooltip_style_guide.md).
7. Check keys, scopes, numerical values, tags and asset references.
8. Report verification limits. Follow VAN-LOC-005 if a pattern is missing.

## Narrative voice (required)

Write from the perspective of the game world. Use details specific to the country, institution or dispute. Use period-appropriate vocabulary and a neutral narrator for facts. Attribute opinions to an actor. Do not invent historical quotations. Do not use an em dash in new authored localization.

Do not describe variables, unlocks, progression systems or other implementation details in narrative prose. Do not promise an outcome before it occurs. Remove generic statements and dramatic filler. Do not repeat the same rhetorical pattern across nearby events. Verify historical and in-game facts. See [Event text guarantees](event_text_guarantees.md).

## Modifier names and display

### MOD-LOC-001: Modifier names (required)

Use a name that reflects the origin or historical condition of the modifier. Use evocative narrative wording when appropriate. Keep the name specific. Do not include numerical effects in the name.

### MOD-LOC-002: Modifier descriptions (required)

Use the native modifier name and effect list. Do not add a separate modifier description or custom GUI explanation. Do not repeat the native effect list.

### MOD-LOC-003: Modifier icons (required)

Use a thematic icon from verified vanilla assets. Select a positive or negative variant where appropriate. Use a neutral variant for ambiguous modifiers if available. Verify the asset path. Record the pattern in the Pattern Library when available.

## Game concepts

### CON-LOC-001: Concept selection (required)

Reuse an equivalent vanilla or existing Tyrone concept. Create a concept only for a complex recurring mechanic that benefits from a definition. Do not create concepts for self-explanatory metrics or individual modifiers. Do not duplicate native information.

### CON-LOC-002: Concept content (default)

Define the term. Explain its general operation and relevant player interaction. Use an informative style. Do not include formulas or precise numerical effects by default. Put those details in their applicable mechanic tooltip.

### CON-LOC-003: Concept formatting (required)

Use relevant icons and semantic colors frequently where they improve clarity. Highlight key mechanics. Use lists when they improve readability. Follow verified vanilla patterns. Do not use decorative icons or misleading effect colors.

### CON-LOC-004: Concept links (required)

Link relevant custom concepts in the same contexts as vanilla concepts, including tooltips. Do not add a separate information button when a concept link is sufficient. Do not introduce recursive references. Do not link concepts in event flavor. Follow TIP-LOC-004 for custom hover depth.

## Dynamic localization

### DYN-LOC-001: Triggered narrative localization (required)

Use dynamic localization for relevant subjects, institutions and political terms. Preserve the main text structure. Adapt terminology to the current situation. Check grammatical agreement for every variant. Provide a valid fallback for conditional text. Do not create full narrative variants by default. Use static text when it is equally accurate.

### DYN-LOC-002: Scope validity and fallbacks (required)

Use dynamic scopes for game entities. Verify availability at display time and for all callers. Provide a narrative fallback for an optional scope. Use an institutional reference when a character is unavailable, if it remains true. Check grammatical agreement. Do not assume a historical character remains in office. Do not show invalid references. A fallback is not required for a scope guaranteed by the script.

### DYN-LOC-003: Localization reuse (required)

Search vanilla and Tyrone for equivalent functions. Reuse an existing function if its behavior matches. Centralize functions used across features. Keep feature-specific functions within their feature. Follow existing naming and folder rules. Do not duplicate logic or modify unrelated legacy functions.

### DYN-LOC-004: Dynamic numerical values (required)

Expose every custom mechanical numerical value dynamically, including fixed balance constants. Use the same source for execution and display. Use verified localization scope access or an equivalent supported data path. Check availability before tooltip evaluation. Use native formatting. Do not duplicate balance constants in text. Do not create unnecessary persistent variables. Verify that displayed parameters or results match execution. Historical dates and non-mechanical prose are not balance constants.

### DYN-LOC-005: Calculated action effects (required)

For a custom calculated action effect, show its formula and applicable limits. Expose coefficients and limits dynamically. Do not show a separately calculated result. Apply to scripted buttons and event options. Preserve native effect output when available. This rule does not apply to progress bar breakdowns. See BAR-LOC-002 and TIP-LOC-006.

## Vanilla language and formatting

### VAN-LOC-001: Localization icons (required)

Use verified vanilla icon identifiers and placement patterns. Preserve automatically generated icons. Use relevant icons in concept descriptions. Do not add decorative icons. Do not duplicate native icons. Do not invent asset paths. Record verified patterns.

### VAN-LOC-002: Text emphasis (required)

Use bold selectively for important narrative terms. Use verified vanilla formatting tags. Preserve native concept and scope formatting. Use semantic colors for mechanics. Do not add arbitrary colors to narrative prose. Do not apply bold to entire paragraphs. Do not combine redundant formatting tags.

### VAN-LOC-003: Terminology and capitalization (required)

Use vanilla terminology and capitalization for mechanical information. Use historical vocabulary in narrative prose. Use game terms when they fit naturally. Link alternative terms only when their meaning matches the concept. Do not invent alternate names for existing mechanics.

### VAN-LOC-004: Localization key reuse (required)

Reuse existing vanilla and Tyrone keys for labels. Centralize recurring custom terminology. Keep feature-specific terms within their feature. Verify each referenced key. Preserve grammatical agreement. Do not fragment narrative sentences unnecessarily. Do not create shared keys for single-use text.

For unverified syntax, see VAN-LOC-005 in [Vanilla patterns](vanilla_pattern_guide.md).

## Localization files (required)

Use `localization/english/` for English localization. Inspect `localization/english/replace/` for existing overrides. Follow the relevant feature naming and location. Use UTF-8 with BOM and `l_english:` for new English files. Preserve the relevant quoting and version-marker convention. Escape quotes and line breaks correctly. Keep existing keys stable. Check all `$key$` references, concept links, icons, format tags and dynamic expressions. Do not translate script identifiers. A universal filename rule remains a review item.

## Review

Check historical specificity, narrative tone, repetition, grammar and concept equivalence manually or with an AI reviewer. Do not use a subjective style heuristic as a blocking linter. The [Golden Dataset](../golden_dataset/README.md) supplies approved examples of presentation behavior. No example in the guides constitutes an approved balance decision.
