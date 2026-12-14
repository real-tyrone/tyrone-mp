# Tyrone MP Vanilla Pattern Library - public evidence baseline v0.1

Target: Victoria 3 1.15.3. Research date: 2026-12-14.

This directory supplements `docs/guides` and the Golden Dataset. It does not replace `.codex/conventions.md`, `AGENTS.md`, or `.codex/verified_modifiers.md`. Keep the existing guide and Golden Dataset paths. Do not change playable files for this step.

## Evidence status

- `RUNTIME_VERIFIED`: exact use tested in the target build. None in this release.
- `TARGET_STATIC_VERIFIED`: exact source implementation observed in target files. None in this release.
- `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE`: target API evidence plus a historical source usage. This is not a target implementation certification.
- `API_DOCUMENTED`: target API or generated documentation establishes an interface, not the complete rendering or integration.
- `HISTORICAL_REFERENCE`: exact earlier example or earlier digest. Recheck against the target source.

Do not promote a record based on stylistic approval, absence from a patch change list, or plausible syntax. Record new evidence with the exact source path, version, revision or hash, caller scope, and test result if authorized.

## Sources

- [Victoria-3-files snapshot](https://github.com/tjysdsg/Victoria-3-files/tree/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game), commit `0e8b62590c36bc9fdd2c8cba3cb5dda255092656`, 2025-06-23. Commit message confirms the update to 1.9.0. This source is not 1.15.3.
- [Modding Digests 1.15.3](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/tree/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3), commit `d77a1c02e69ce377d9d2a613118f5b29c266a165`, 2026-12-01. Contains generated API documentation, file-change lists, and some type schema documents. It is not a full source snapshot.
- [1.15.3 file changes](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/changes_files.md) includes `custom_tooltip.gui`, `tooltip.gui`, English modifier and trigger localization. This is a reason to recheck presentation against the target. It is not proof of compatibility for earlier code.
- Primary target source for local agents: `F:\SteamLibrary\steamapps\common\Victoria 3\game`. Use only after the installed version is checked. Keep it read-only.

## Agent procedure

1. Select the applicable rule and Golden Dataset example.
2. Search `patterns.jsonl` by ID, category, symbol, or rule.
3. Read the status and limitations, not just the syntax.
4. Check the target installation for a matching implementation and evaluation context.
5. Prefer native tooltip output. Use a custom implementation only when necessary.
6. Record exact evidence. Do not invent a getter, formatter, modifier, asset, or scope.
7. Use static checks by default. Do not run Victoria 3 without explicit user authorization.
8. If no verified implementation satisfies a requirement, report the limitation or select a verified equivalent. Do not promote an unresolved candidate.

## Index (19 records)

| ID | Pattern | Status | File |
|---|---|---|---|
| VP-LOC-001 | Reuse native modifier labels | `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE` | [localization.md](localization.md) |
| VP-LOC-002 | Concepts, alternate labels, numeric formatting | `HISTORICAL_REFERENCE` | [localization.md](localization.md) |
| VP-DYN-001 | Country and capital references | `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE` | [dynamic_localization.md](dynamic_localization.md) |
| VP-DYN-002 | Character validity and fallback | `API_DOCUMENTED` | [dynamic_localization.md](dynamic_localization.md) |
| VP-DYN-003 | Expose a script value and calculation description | `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE` | [dynamic_localization.md](dynamic_localization.md) |
| VP-DYN-004 | Saved numeric scopes and variable getters | `API_DOCUMENTED` | [dynamic_localization.md](dynamic_localization.md) |
| VP-DYN-005 | Custom localization registry | `API_DOCUMENTED` | [dynamic_localization.md](dynamic_localization.md) |
| VP-BAR-001 | Native periodic progress factors | `HISTORICAL_REFERENCE` | [progress_bars.md](progress_bars.md) |
| VP-BAR-002 | Native periodic progress breakdown and binding | `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE` | [progress_bars.md](progress_bars.md) |
| VP-BTN-001 | Separate visibility, availability, selection, and cooldown | `HISTORICAL_REFERENCE` | [scripted_buttons.md](scripted_buttons.md) |
| VP-TIP-001 | Custom trigger tooltip | `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE` | [tooltips.md](tooltips.md) |
| VP-TIP-002 | Custom effect tooltip and hidden internal effects | `API_DOCUMENTED` | [tooltips.md](tooltips.md) |
| VP-SCOPE-001 | Filter a percentage of eligible states | `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE` | [iterators.md](iterators.md) |
| VP-SCOPE-002 | Apply an effect to eligible states | `API_DOCUMENTED` | [iterators.md](iterators.md) |
| VP-EVT-001 | Conditional triggers and effects | `API_DOCUMENTED` | [events.md](events.md) |
| VP-EVT-002 | Weighted random effects | `API_DOCUMENTED` | [events.md](events.md) |
| VP-EVT-003 | Trigger subsequent event and preserve scopes | `API_DOCUMENTED` | [events.md](events.md) |
| VP-MOD-001 | Native timed modifiers and semantic display | `API_DOCUMENTED` | [modifiers.md](modifiers.md) |
| VP-GUI-001 | Inject a modular journal-entry widget | `HISTORICAL_REFERENCE` | [gui.md](gui.md) |

## Open work

See [unresolved_patterns.md](unresolved_patterns.md). No runtime tests have been performed. No full target source snapshot was found.

The library contains short syntax references and original agent instructions. Do not redistribute full proprietary vanilla files.
