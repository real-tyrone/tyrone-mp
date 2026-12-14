# Journal entry design guide

Status: consolidated. Apply to new and changed entries, bars and buttons.

## Find the implementation

Read `common/journal_entries/`, `common/journal_entry_groups/`, `common/scripted_progress_bars/` and `common/scripted_buttons/` for the feature. Find related effects, triggers, values and localization. Inspect `gui/journal_entry_widgets/` if applicable. Follow `.codex/conventions.md` for filenames.

Tyrone references at the recorded commit: `je_tyrone_prussian_german_question` in `common/journal_entries/tyrone_germany.txt` and German bars in `common/scripted_progress_bars/tyrone_germany_scripted_progress_bars.txt`. These are reference implementations, not approval of every existing design.

## Journal entry text

### JE-LOC-001: Narrative purpose (required)

Describe the historical situation and the problem. Let the player infer the aim. Keep mechanical objectives in the native objective display. Do not force a concluding instruction or repeat visible conditions.

### JE-LOC-002: Narrative register (required)

Use a historical-academic register. Use specific actors and institutions. Avoid theatrical rhetoric, generic filler and technical interface terminology.

### JE-LOC-003: Concepts and scopes (required)

Actively identify natural opportunities for vanilla concept links where a term matches their meaning. Preserve singular and plural forms. Use dynamic scopes for relevant game entities. Verify identifiers and data functions. Do not force terms or duplicate a concept link unnecessarily.

### JE-LOC-004: Description length (guidance)

Aim for 60-100 words for a major entry and 30-60 words for a minor entry. Use separate paragraphs when needed. Do not add filler to reach a target. Do not apply these ranges as hard lint limits.

### JE-LOC-005: Titles (default)

Use an action-oriented title when the objective is clear. Use a historical term for an open-ended or international situation. Do not put a formula or objective checklist in the title.

### JE-LOC-006: Objective grouping (required)

Display individual conditions for short sets of up to four states or countries. Group large sets or regional conditions. Use verified native iterator and filter patterns for grouped conditions. Verify the quantifier and weighting. Do not assume a percentage of states equals a percentage of population.

### JE-LOC-007: Current status (default)

Omit additional status text by default. Show status only if it provides relevant information not already present. Do not repeat bar values or objective conditions.

### JE-LOC-008: Reward preview (required)

Use the native event preview for completion rewards. Show modifier names and duration in the preview. Expose modifier effects on hover within that preview. Distinguish guaranteed and optional outcomes. Do not duplicate the reward in the JE GUI. Verify the preview structure.

## Progress bars

### BAR-LOC-001: Name and description (required)

Use a concise immersive name that identifies the quantity. Use the native breakdown. Do not add a description or concept solely for a self-explanatory bar. If an explanation is necessary, place it in an appropriate tooltip.

### BAR-LOC-002: Breakdown (required)

In the primary tooltip, show the factor name followed by its effective contribution. Do not add the source value beside the factor name. Provide a secondary tooltip for every factor with a non-obvious contribution. Show the current source value, formula, coefficients, thresholds, applicable caps and floors, and calculated contribution. Expose mechanical values dynamically. Omit the secondary tooltip only when the contribution is fully self-explanatory. Do not use a game concept as a substitute for a factor calculation tooltip. Verify the native pattern. See [GD-INF-001 Revision 1](../golden_dataset/GD-INF-001.md).

### BAR-LOC-003: Inactive factors (required)

Display inactive factors separately as potential contributions. Use neutral formatting. Show activation requirements in the secondary tooltip. Do not include inactive contributions in the current total.

### BAR-LOC-004: Scaled modifiers (required)

Keep scaled modifiers separate from bar tooltips. Attach them to the JE through the verified native mechanism when supported. Do not add an extra effect tooltip, min/max effect preview or a duplicate effect display for the bar. Show the modifiers through their native JE display. Let the player observe changes during play. This does not suppress formula limits for the bar's contributing factors (TIP-LOC-006).

### BAR-LOC-005: Segmentation (required)

Use segmented bars for thresholds that trigger events, situations or fixed stage modifiers. Use the native simple bar for linear progression or scaled modifiers. Do not add decorative segments. Verify native threshold behavior.

### BAR-LOC-006: Visible values (required)

Show the current value and drift. Do not add forecast dates, qualitative labels or extra calculations. Preserve the native target scale where applicable.

Inspect `name`, `desc`, `second_desc`, change descriptions and the host widget if present. Do not assume all fields are required. Distinguish higher values from beneficial outcomes. Follow the appropriate native direction and color semantics.

## Scripted buttons

### BTN-LOC-001: Names (default)

Use a verb-led action name by default. Use an institutional or programme name for a lasting structural reform when appropriate.

### BTN-LOC-002: Descriptions (default)

Omit button descriptions by default. Use a short historical description for an important decision or reform when necessary. Do not duplicate effects. Do not use this exception to add GUI explanatory paragraphs (INF-LOC-002).

### BTN-LOC-003: Requirements and costs (required)

Use native trigger and effect tooltips. Show fulfilled and unfulfilled requirements. Distinguish costs from eligibility. Do not show costs on the face of the button by default. Keep the tooltip self-contained.

### BTN-LOC-004: Visibility (default)

Show unavailable buttons by default, including cooldown and technology restrictions. Hide mutually exclusive paths that do not apply. Keep visibility and eligibility separate. Explain the disabled state in the tooltip.

### BTN-LOC-005: Cooldowns (required)

Use the native cooldown display for individual cooldowns. For a shared cooldown, or when the native display is unavailable, show the dynamic remaining duration only in the button tooltip or Desc. Do not put it on the button surface or in a separate GUI label. Omit the remaining-duration line when the cooldown expires. Link the reusable Shared Policy Cooldown concept where applicable. Verify the target-version method. See [GD-BTN-002 Revision 2](../golden_dataset/GD-BTN-002.md).

### BTN-LOC-006: Custom effects (required)

Use native effect output first. Add only missing gameplay effects to custom localization. Follow native formatting. Expose values dynamically. Hide technical flags. Apply DYN-LOC-005 to calculated custom action effects.

## Acceptance checks

Check the native reference, text types, bar behavior, scope validity, inactive factors, current values, costs, disabled states and effect previews. Check that the player can understand the choice before activation. Do not alter approved mechanics to simplify display. Do not impose a new GUI layout on legacy entries.
