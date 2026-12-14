# Tooltip and rules text guide

Status: consolidated. Apply to new and changed mechanical text.

## Native display (required)

Use a matching vanilla effect, modifier, cost or trigger display when available. Inspect the script, localization and GUI. Use custom text only for missing or incorrect native information. Do not duplicate a native effect list. Do not conceal a cost, restriction, harmful effect or important outcome. Make it accessible before the decision. Follow [Vanilla patterns](vanilla_pattern_guide.md).

## Tooltip rules

### TIP-LOC-001: Numerical effect formatting (required)

Show the numerical value before the effect name for simple custom effects. Follow vanilla modifier formatting. Show factor names before contributions in progress bar breakdowns. Use the correct sign and unit. Use semantic colors. Use dynamic values. Do not use complete sentences or decorative icons for simple numerical effects. Follow VAN-LOC-001 for applicable verified icon patterns. Preserve native effect text.

### TIP-LOC-002: Custom trigger tooltips (required)

Describe the complete requirement. Show the current value for numerical requirements. Use dynamic values and relevant concepts. Preserve native requirement indicators. Use correct units. Do not expose internal names. Ensure the text matches the actual trigger. Use native trigger output first.

### TIP-LOC-003: Effect grouping (required)

Group effects by their target scope. Preserve native headings and indentation. Show individual scopes for short sets. For large repeated effect sets, use a compact group and secondary tooltip if a verified pattern supports it. Use this exception rarely. Do not introduce arbitrary category headers. See JE-LOC-006 for objective grouping.

### TIP-LOC-004: Tooltip depth (required)

Use at most one secondary custom tooltip level. Put essential information in the primary tooltip. Put additional calculations and breakdowns in the secondary tooltip. Preserve native concept links and native hover behavior. Do not create custom chains beyond the secondary level. Do not create redirect-only or circular tooltips.

### TIP-LOC-005: Numerical precision (required)

Use native numerical formatters. Select precision by value type. Use integers for discrete quantities. Use enough precision for fractional contributions. Use native abbreviations for large quantities. Preserve signs and units. Do not display unnecessary decimals. Do not round a nonzero contribution to zero. Verify formatter syntax in vanilla.

### TIP-LOC-006: Mechanical limits (required)

Show the effective contribution in the primary progress breakdown. Show minimum and maximum contributions, multipliers and diminishing returns in the secondary tooltip. Use dynamic limits. Ensure the formula matches the script. Do not add limits to the primary progress breakdown. For calculated custom action effects, DYN-LOC-005 takes precedence: show the formula and its limits, not a separately calculated result.

## Information hierarchy

### INF-LOC-001: Functional redundancy (required)

Keep action tooltips self-contained. Show all relevant requirements, current numerical values, costs and effects. Allow repetition of GUI statistics in requirement tooltips. Preserve native output. Remove redundant custom explanations that add no information. Do not require the player to consult a different widget to understand an action.

### INF-LOC-004: Effect display order (required)

Preserve the native effect display order. Follow script order for custom effects. Preserve scope grouping and indentation. Do not separate benefits and drawbacks artificially. Do not reorder effects by perceived importance. Do not change execution order for presentation purposes. Preserve dependencies.

| Information | Place |
|---|---|
| Current state | Native value or bar |
| Objective | Native objective display |
| Requirements and costs | Action tooltip |
| Fixed custom action effect | Dynamic value and effect name |
| Calculated custom action effect | Dynamic formula and limits |
| Progress bar contribution | Primary breakdown |
| Source value and bar formula | Secondary tooltip |
| Scaled JE modifier | Native JE modifier display |
| Recurring mechanic definition | Game concept |
| Implementation detail | Omit |

## Write rules text

Use one fact per sentence for explanatory text. Name the subject. Use consistent terminology. Use explicit conditions. Use lists for independent items when useful. Distinguish a percentage change from percentage points. Distinguish a final value from a change. Do not compress a formula into ambiguous prose. Use native capitalization and verified concept links. Follow DYN-LOC-004 for all custom mechanical numbers.

## Validation

Check positive, negative, zero, capped and unavailable values. Check the target scope. Check current requirement values and costs before activation. Check the tooltip against the executed effect. Verify order and grouping. Record the vanilla file and object. Report visual rendering as untested without runtime evidence.
