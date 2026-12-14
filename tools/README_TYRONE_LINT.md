# Tyrone deterministic validation — initial implementation

Status: **provisional**. This package implements the Python integration and a reproducible Tiger source import and table migration. The Rust build and a real scan of Tyrone with Victoria 3 1.15.3 have not been run in the chat environment. Do not mark the roadmap phase complete until those tests pass and the remaining semantic migration is reviewed.

## Install in the AIDOCS checkout

1. Extract the archive at the root of `tyrone-mp-AIDOCS`. Do not extract into the playable mod.
2. Install Python 3.10+, Git and Rust with Cargo (Rust 1.88+ and rustfmt; Windows MSVC build tools if required). Use the official Rust installer: https://rustup.rs/ .
3. Run these commands in the repository root, not in the game folder.

```powershell
python -m unittest discover -s tests/lint -v
python -m tools.tiger_updater
python -m tools.tyrone_lint --doctor
python -m tools.tyrone_lint --json > tyrone-lint-report.json
```

The default game installation is `F:\SteamLibrary\steamapps\common\Victoria 3`. Use `--game "<installation root>"` on both tools to change it, or set `TYRONE_GAME`. `--game` also accepts the `game` subdirectory. The updater downloads pinned public source and documentation, not the game itself. To use an already available pinned Git checkout and dumps, pass `--source` and `--logs` to the updater. Local dumps must be from the target version; the program cannot authenticate user-supplied dump provenance.

## Local Tiger distribution

- Source: https://github.com/amtep/tiger/tree/7c9ddf1397c4269493a56fe14bf7c136f811e7f2
- Source license: GPL-3.0-or-later. Retain all original notices, source and LICENSE when distributing the modified build. The package does not redistribute the upstream binary or game files.
- Documentation: https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/tree/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs
- Project policy: https://github.com/real-tyrone/tyrone-mp/blob/1a0cf3c39cd763ce4c32c02d72101bbf9a038de7/.codex/conventions.md

The updater imports a specific upstream commit into a staging directory. It verifies the commit, imports the target dumps, applies six explicit scope additions and two event-target migrations, runs Tiger's own `munch-script-docs` and `munch-data-types` generators, applies eight documented effect validators, formats, builds and tests the source. It only moves the staging source to `tools/tiger/` after the build and upstream test command succeed. It removes the nested `.git` directory, not the parent Git checkout. It never pushes or creates a separate remote. Existing `tools/tiger` is not overwritten. If a command fails, it retains the staging directory and returns a nonzero exit code. Internet access is needed for the initial source, dumps and Cargo dependencies; ordinary lint scans do not require Internet access.

The generator marks unresolved additions `UncheckedTodo` and obsolete entries `TODO: REMOVED`. The report lists these counts, hashes, changed files and migration gaps. It does NOT silently certify the entire engine as compatible or change Tiger's advertised game version. Generated datatype changes can require additional edits in handwritten code. If compilation fails, inspect the actual Rust compiler errors. Do not remove validators or suppress diagnostics just to compile.

The eight effect migrations are `add_decree`, `remove_decree`, `destroy_power_bloc`, `leave_power_bloc`, `change_power_bloc_name`, `enact_law`, `establish_cossack_host`, `remove_cossack_host`. They reuse existing Tiger argument validators and scope types. Evidence: target `effects.log` at the pinned digest commit. They are static implementation candidates, not engine runtime results. The additional scopes are political_movement_category, container, harvest_condition_area, ai_regional_objective, ai_strategic_region_stance_type, ai_regional_objective_type. The target migrations extend `region` and add `ai_become_subject_value` with a country argument. Scope names and target signatures come from `event_scopes.log` and `event_targets.log`.

The updater writes `TYRONE_TABLE_UPDATE.patch`, `TYRONE_UPDATE_REPORT.json`, `TYRONE_CHANGES.md` and `TYRONE_BUILD.json` inside the imported source. Keep the patch and report for review. Do not publish Cargo build output or temporary staging directories. Add appropriate ignore rules to the repository after checking its existing policy. Keep the source, license and provenance under version control if authorized.

## Normal validation

```powershell
python -m tools.tyrone_lint
python -m tools.tyrone_lint --json
python -m tools.tyrone_lint --doctor
```

The unified scan is read-only. It runs the Tyrone rules and invokes the locally built `vic3-tiger` with `--game`, `--config`, `--json`, `--no-color` and the mod root. It does not interpret exit code zero as a clean mod. Tiger normally returns zero after reporting problems. The wrapper validates the report schema and normalizes its diagnostics, preserving native severity, confidence, all relative pointers and information. Weak errors become warnings; fatal stays fatal. The default configuration checks English localization only. It passes no suppression file. Inline `#tiger-ignore` markers are reported for approval. Do not suppress errors or change rule settings without explicit permission.

Exit codes: 0 = full certified scan with no blocking errors; 1 = full certified scan with blocking errors; 2 = incomplete scan (missing dependency, mismatch, malformed output, provisional Tiger coverage, or another validation blocker). This initial package intentionally produces 2 for an updated but uncertified build. The diagnostic results remain available. No feature to self-certify is provided. Do not edit the stamp to bypass the compatibility gate.

The JSON diagnostic record has `source`, `rule`, `path`, `line`, `severity`, `native_severity`, `confidence`, `message`, `anchor`, `locations`, `info`, and a candidate stable `fingerprint`. It excludes the line number and absolute paths from the fingerprint. It does not deduplicate distinct diagnostic occurrences. Phase 7 must compare multisets and handle changed severity, moves, edited anchors and dependency-induced errors. Full baseline/diff modes are not implemented yet.

## Tyrone rule coverage

- Explicit category file names, regional/suffix conventions and legacy whole-file overrides are handled conservatively. General unclassified filenames are not assumed custom. No universal internal key prefix is imposed.
- Formatting checks: decimal leading zero, spacing around simple assignments, trailing whitespace, BOM in English localization (warning), em dash in clearly custom files, UTF-8 read warnings.
- Database checks: prohibited modes, prohibited INJECT for effects/triggers, multiple plain definitions in selected databases, documented duplicate exceptions, the intentional yearly on-action mask, positive vanilla key matching for explicit override categories. The vanilla index does not prove a missing key is custom and is not a full load-order implementation.
- Architecture checks: configurable nesting warning and TODO/FIXME warning in clearly custom files. Tiger owns engine parsing, missing references, localization keys, concepts, scopes and argument validation. No duplicate semantic validator is added.
- Not implemented: complete mixed-event classification, full database directive load-order simulation, exact duplicate nested blocks, exhaustive style formatting, complete rule coverage of categories not explicitly defined. Do not present these as checked. Full baseline-aware blocking is phase 7.

## Review gates before phase 6 is complete

- Compile the updated Rust workspace against the pinned source and target dumps.
- Inspect generated entries that still use `UncheckedTodo`, removed APIs, scope mappings, existing changed validators, new database schemas and datatypes. Validate typed parameters and reference lookups against target-version vanilla; do not claim support solely from a name match.
- Run a real full Tyrone + Tiger scan on the local 1.15.3 installation. Compare representative fixtures with the old Tiger build and verify expected invalid cases are still detected.
- Review existing conventions and false positives. Do not create the baseline yet to hide incomplete migration or broad suppressions.
- Update the compatibility certificate and tool version policy through an explicit reviewed change only after these gates pass.

Python unit tests use synthetic fixtures and a mocked Tiger subprocess for the integration test. They do not prove Rust compilation, engine behavior, or full-repository scan results.

## Phase 7 extension (V0.2)

The unified CLI now also supports `--full`, `--diff`, `--staged`, `--base` and owner-only `--create-baseline`. Read [README_TYRONE_BASELINE.md](README_TYRONE_BASELINE.md) before generating any baseline. Real Tiger compilation and semantic certification remain pending. The Phase 7 package supersedes the earlier Phase 6 ZIP.
