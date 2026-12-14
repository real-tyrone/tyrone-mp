# 10A - Initial installation acceptance

Run this once during local framework deployment and repeat affected checks only after significant infrastructure or game-version changes. Use the actual AIDOCS checkout and installed target game. Follow existing AGENTS instructions and owner authorization boundaries.

## 1. Environment and source evidence

- Confirm the checkout root, branch, HEAD, status, remote and existing changes. Record the exact source commit and installed game version. Read `.metadata/metadata.json` and launcher rawVersion. Confirm Python 3.11+, Git, Rust 1.88+ (or actual upstream requirement), Cargo, rustfmt and Windows build tools if required. Do not install tools silently or overwrite existing work.
- Use the target-version vanilla files and pinned Modding Digests. Resolve the Phase 5 unresolved patterns from actual source where possible. Record file, line, version and evidence. Separate static examples, API documentation, style approval and runtime evidence. Keep unresolved engine questions explicit.
- Complete the documented Tiger migration. Inspect new `UncheckedTodo` entries, removed APIs, typed arguments, scope transitions, datatype changes and database validators. Run the updater, compiler and Rust tests; inspect actual output. The updater is a starting point, not proof of complete coverage. Never change the coverage stamp, advertised version or suppress diagnostics merely to pass. Document any residual unsupported mechanics and owner-reviewed certification.

## 2. Run the existing automated suites

From the AIDOCS root, PowerShell:

```powershell
python -m unittest discover -s tests/lint -v
python -m unittest discover -s tests/mcp -v
python -m tools.tyrone_lint --doctor
```

Record the actual test totals, skips, failures and command exit codes. The supplied 61 passing tests are historical fixture evidence, not the local result. Some subprocess fixtures are platform-specific. A skipped fixture must not be reported as a pass. Inspect all failures; repair infrastructure defects only within the authorized setup scope. Run the affected tests again and rerun the suites before acceptance.

## 3. Real Tiger and unified linter

Run `python -m tools.tiger_updater` if the pinned local source and build are not installed yet. See [Phase 6](../../tools/README_TYRONE_LINT.md). Do not overwrite an existing Tiger source checkout. Finish the necessary semantic migration before certification.

Run `python -m tools.tyrone_lint --full --json` and retain the output outside the checkout (or an owner-approved local ignored location). Record the real Tiger binary hash, coverage status, target version, diagnostics and blockers. A complete scan with known legacy errors may return 1. Exit 2 or status `incomplete` is not a successful scan. A clean full scan is not required for initial baseline creation; complete, compatible validation is required.

Use a disposable copy or temporary fixture mod to test the real executable and wrapper. Keep the fixture version and game root identical to the deployment target. Use verified native syntax from the target game. First run a valid control, then inject one known error at a time. Compare full structured diagnostics, not only exit codes. Suggested minimum cases:

| ID | Isolated change | Required observation |
| --- | --- | --- |
| L01 | Valid native effect and valid matching scope | No new diagnostic for the tested statement compared with the control |
| L02 | Unknown static event or modifier reference | Tiger reports the expected missing reference at the relevant location |
| L03 | Known effect used in an invalid scope or with an invalid argument | Tiger reports the relevant scope or argument error |
| L04 | One new 1.15 effect with known valid and invalid scope | Updated Tiger accepts the verified valid case and rejects the invalid case |
| L05 | Wrong category-specific name / forbidden scripted-effect INJECT | Tyrone diagnostic identifies the rule and file |
| L06 | Missing binary, malformed report or provisional coverage (use an isolated fixture) | Unified validator reports incomplete; it never passes |

Do not inject errors into the actual mod, change trusted settings or use a game launch as a static test. These are small executable regression fixtures, not AI benchmark prompts. If a valid case is flagged, inspect evidence and correct the validator, not the gameplay control. If an invalid case is missed, mark the corresponding coverage gap. No requirement to make every legacy diagnostic disappear.

## 4. MCP and agent integration

Follow [Phase 9](../../tools/README_TYRONE_MCP.md). Preserve original AGENTS.md as detailed policy and merge configuration. Check all seven skills for valid front matter and existing guide paths. Verify the router retains binding rules, including final-only performance review. Use `python -B -m tools.tyrone_mcp --fetch-api` to obtain pinned verified documentation and index local sources. Record source versions, index notes and missing files; do not treat an unavailable API as complete. Restart or reload Codex if required and verify real tool and skill discovery.

In one installation session, exercise the tools with a few targeted queries (not separate AI benchmark tasks). Confirm that each returns the expected source and bounded result. Examples:

- `lookup_definition`: a known Tyrone definition and a known vanilla definition, compared with their actual files.
- `lookup_api`: a known trigger/effect and getter, with correct target scope or return type; use `enact_law` and `Scope.GetCountry` if suitable.
- `search_examples`: retrieve GD-INF-001 and GD-BTN-002. Verify the secondary factor tooltip requirement and shared cooldown only in hover, not surface.
- `find_references`, `read_source`, `lookup_asset`: check one actual reference, one bounded excerpt and one existing asset against disk.
- `refresh_index`: create/edit/delete a small temporary fixture file in a disposable copy; check freshness and deletion. Do not change actual gameplay for a smoke test.
- `validate_repository` and `get_validation_report`: verify real full scan and bounded report. After baseline approval, verify diff mode. Missing trusted reference must be incomplete, not pass.

Check skill discovery and task routing without launching extra agents. During normal local setup, verify that Codex can consult relevant guides and the approved example; if skill activation cannot be observed, mark it pending until a real task provides evidence. A direct stdio process test does not prove client integration.

## 5. Owner approval and baseline-dependent acceptance

Install the complete protected policy (including Phase 10 and Phase 11 files) before initial baseline approval. Follow [Phase 7](../../tools/README_TYRONE_BASELINE.md). Owner approval of the trusted commit and baseline is mandatory; the agent must not invent a trusted SHA, self-certify or commit/push without explicit authorization. If approval is not available, finish independent checks and report this gate as BLOCKED. No further baseline mutation is needed for Phase 10 itself.

After approval, verify an unchanged approved checkout with `python -m tools.tyrone_lint --diff`; also verify `--staged` against an equivalent Git index. Use a disposable temporary Git repository or authorized isolated copy with equivalent fixture policy to exercise regressions, without altering the approved baseline or real working tree:

| ID | Test | Required observation |
| --- | --- | --- |
| B01 | Existing legacy diagnostic, unchanged | Legacy; no new block |
| B02 | Add another occurrence or increase severity of a blocking diagnostic | New/worsened; block |
| B03 | Delete a referenced definition while leaving the caller unchanged | Indirect regression detected in caller |
| B04 | Correct legacy diagnostic; advance approved reference in isolated fixture; reintroduce it | Ratchet blocks reintroduction |
| B05 | Stage valid snapshot; add an unstaged invalid change | Staged and working-tree reports differ correctly |
| B06 | Alter a protected guide/rule/baseline or use mismatched environment in fixture | Incomplete or blocking policy result; never pass |

Do not create a real baseline from incomplete scans. Record known legacy fatal diagnostics for owner attention; do not automatically rebalance or clean them up. Do not approve policy changes to suppress tests.

## 6. Acceptance record

Use `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, or `NOT APPLICABLE` with evidence for each check. A required check that is skipped, unexecuted or blocked does not count as passed. Separate fixture, real static, real client and runtime evidence. Deployment is READY FOR STATIC DEVELOPMENT only when applicable mandatory local gates pass, trusted baseline is approved, and material coverage limits are disclosed. Otherwise report PARTIAL / BLOCKED. Do not claim runtime, multiplayer synchronization or measured performance validation. No Victoria 3 launch, save manipulation or gameplay tests unless the owner explicitly requests them. Phase 10B begins only when the owner actually uses the installed framework.
