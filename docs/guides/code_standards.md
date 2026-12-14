# Code standards and repository layout

Status: existing policy and approved lint design. Unapproved details remain review items. The authoritative layout source is `.codex/conventions.md`.

## 1. Required layout procedure

Read the latest `.codex/conventions.md`. Locate the category for the new definition. Apply its exception before you apply the general rule. Use one file per nation or major entry in `common/` and `events/` unless the category has a different rule. Use the existing file when it is the correct destination. Do not create a feature file in every category if an exception specifies a national or shared file.

Do not invent a category exception. Do not rename legacy files or move their contents unless the task authorizes this work. Do not assume a `tyr_` or `tyrone_` prefix is required for every internal identifier. Preserve existing identifiers and use the approved convention for new identifiers. A universal identifier-prefix rule is still a review item.

## 2. Selected category examples

These examples come from `.codex/conventions.md` at the reference commit. They are not a replacement for the complete file.

| Category | Custom destination | Vanilla destination |
|---|---|---|
| `common/amendments/` | `tyrone_amendments.txt` | `vanilla_amendments.txt` |
| `common/buildings/` | `tyrone_buildings.txt` | `vanilla_buildings.txt` |
| `common/game_concepts/` | `tyrone_concepts.txt` | Follow the category rule |
| `common/journal_entry_groups/` | `tyrone_journal_entry_groups.txt` | `vanilla_journal_entry_groups.txt` |
| `common/scripted_effects/` | `tyrone_<nation>_scripted_effects.txt` or `00_tyrone_scripted_effects.txt` | `00_vanilla_scripted_effects.txt` |
| `common/scripted_triggers/` | `tyrone_<nation_or_major_entry>_scripted_triggers.txt` or `00_tyrone_scripted_triggers.txt` | `00_vanilla_scripted_triggers.txt` |
| `common/scripted_progress_bars/` | `tyrone_<nation_or_major_entry>_scripted_progress_bars.txt` or `00_tyrone_scripted_progress_bars.txt` | `00_vanilla_scripted_progress_bars.txt` |
| `common/script_values/` | `tyrone_<nation>_script_values.txt` or `00_tyrone_script_values.txt` | `vanilla_script_values.txt` |
| `common/scripted_buttons/` | `tyrone_<nation>_scripted_buttons.txt` or `00_tyrone_scripted_buttons.txt` | `00_vanilla_scripted_buttons.txt` |
| `events/` | `tyrone_<nation_or_major_entry>.txt` or `00_tyrone_generic.txt` | Preserve existing vanilla override files |

Use the special rules for `on_actions`, `defines`, mixed event files and whole-file masking. In particular, preserve `common/on_actions/00_on_actions_yearly.txt` and its intentional masking behavior.

## 3. Formatting

Use the existing indentation style in the relevant file. The inspected German JE and Italian event files use tabs. Use spaces around operators. Use clear block boundaries. Write fractional literals with a leading zero. Remove trailing whitespace on changed lines. End new files with a newline. Preserve the required encoding.

Do not reorder PDXScript properties, instructions or repeated keys. Do not format unrelated lines. Do not apply a generic YAML or JSON formatter to PDXScript. Do not apply a formatter that loses duplicate keys, comments or ordered instructions.

Review items: exact inline-block policy, maximum blank lines, line endings, comment layout and category-specific identifier patterns. Set these rules after owner approval.

## 4. Lint scope (required design)

Read the full codebase when a check needs definitions or references. Report new violations introduced by the diff. Do not block a task on existing violations that the diff does not introduce or worsen. Include new broken references in legacy files when a change causes them.

Use stable violation identities. Do not use a line number as the sole identity. Do not expand the baseline to suppress new errors. Do not rename or reformat legacy code to satisfy the lint tool.

Deterministic checks: approved folder and filename rules, approved identifier rules, formatting, exact duplicate blocks, static references, unauthorized duplicate definitions, nesting threshold, prohibited development markers, missing static localization, duplicate keys, missing static concepts, invalid format tags and em dash. The approved JE and event word ranges are guidance only and must not become blocking length checks.

Use the vanilla collision check to report redefinitions without the supported explicit override mechanism. Exclude categories where that mechanism is not applicable. Do not require a new override registry. Do not use heuristic style checks, lifecycle analysis or multiplayer exploit detection as lint gates. Do not implement performance lint scoring.

Do not lint narrative tone, historical immersion, emphasis quality, concept relevance, redundancy, dynamic-value equivalence or vanilla visual fidelity with subjective heuristics. A static missing reference is distinct from a dynamic reference that cannot be resolved statically. Report unsupported cases as review items, not confirmed violations. No lint tool or CI integration is introduced by this guide. A threshold or convention not yet approved is not a blocking rule.
