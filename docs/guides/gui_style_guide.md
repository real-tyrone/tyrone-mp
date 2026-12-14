# GUI style guide

Status: consolidated for localization and information hierarchy. Existing technical procedures remain in effect.

## 1. Design for use in multiplayer (required)

Show the current state and the decision first. Keep common actions accessible without unnecessary scrolling. Put secondary explanations on hover. Do not remove information that the player needs to act. Use native widgets, text icons, formatting and navigation where possible.

Use the Latin American Patronage presentation as a Tyrone MP quality reference where applicable, as specified by AGENTS.md. Find the current widgets by key. `localization/english/tyr_lap_compact_dashboard_l_english.yml` is an example of a compact summary with separate hover content. Do not assume every system requires its layout.

## 2. Information hierarchy

### INF-LOC-002: GUI explanatory text (required)

Preserve the historical JE description. Use titles, icons, values and native GUI elements. Place mechanical explanations inside tooltips. Do not add visible explanatory paragraphs to GUI sections. Add visible explanatory text only if the user explicitly requests it. Do not repeat tooltip content.

### INF-LOC-003: GUI headings and labels (required)

Preserve native headings and functional labels for individual elements. Use spacing and native separators. Do not add custom section headings or generic category labels. Do not duplicate information already communicated by individual elements.

| Information | Place |
|---|---|
| Primary state | Visible value or native widget |
| Current quantity and trend | Native value or bar |
| Related values | Compact rows or table |
| Action | Visible control |
| Requirements, effects and trade-offs | Self-contained action tooltip (INF-LOC-001) |
| Causes, formulas and definitions | Applicable tooltip or concept |
| Developer state and internal keys | Omit |

Do not create a new help window solely to follow another mod's convention. Do not add visible help text without an explicit request. Do not require a fixed number of columns or font size before owner approval.

## 3. Widget and binding procedure

1. Find the exact vanilla widget and its definition.
2. Find the localization, data functions and bindings that it uses.
3. Confirm the type of each data expression.
4. Confirm the scope at each call site.
5. Copy the required structure.
6. Change only the parts that the task needs.
7. Check empty, disabled, inactive and observer states where applicable.

Use `gui/`, `gui/journal_entry_widgets/`, `gui/scripted_widgets/`, `data_binding/` and `common/scripted_guis/` according to the existing implementation. Do not assume all widgets require a scripted GUI. Do not add a simulation variable for a purely visual control if a supported player-local mechanism exists.

Do not change a native control's click or hover behavior inadvertently. Do not introduce new GUI-time global iterations. Prefer a native value or a suitable existing cached value. Check the freshness of values that control a player action. See [Performance review](performance_review_guide.md).

## 4. Presentation defaults

Use brief labels and exact values. Put the reason for the value on hover. Use a concept link in running text where vanilla uses one. Use verified native icon placement patterns (VAN-LOC-001). Use a bar for a meaningful bounded quantity. Follow BAR-LOC-005 for segmentation and BAR-LOC-006 for visible values.

Check the longest possible country and character names. Check wrapping, scrolling, clipping, scaling, zero values and missing targets. Do not reduce the font until you check whether shorter labels or an existing responsive layout can solve the problem.

## 5. Validation

Inspect the GUI and localization statically. Record the native reference and the changed bindings. Report runtime rendering as untested unless the user supplies evidence or authorizes a game test. Do not launch the game or capture game screenshots by default.
