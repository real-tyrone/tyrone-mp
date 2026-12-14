# Tyrone Legacy Baseline and Diff Validation (Phase 7)

Status: Python implementation and fixture tests complete. Real Tiger 1.15.3 migration, compilation and repository validation remain required. Do not generate or commit a real baseline with provisional Tiger coverage. Do not modify the coverage stamp just to bypass this requirement.

## Requirements

- Python 3.11 or newer (file_digest), Git, and the Phase 6 local Tiger source and verified compiled binary.
- The installed Victoria 3 1.15.3 game root. The default is `F:\SteamLibrary\steamapps\common\Victoria 3`; use `--game` or `TYRONE_GAME` to override it.
- An owner-approved immutable commit SHA. The approved ref must contain all validation policy files and tracked vendored Tiger source. Do not track Cargo build products. Keep the local binary and `TYRONE_BUILD.json` in `tools/tiger/` as produced by the updater.
- Keep the official mod checkout and playable mod unchanged. Work in AIDOCS.

## Initial owner workflow

1. Finish Phase 6. Compile the updated Tiger and run the real integration tests. Resolve version warnings and review unsupported validators. An owner-approved certification must reflect actual evidence; the current updater deliberately records `coverage: provisional`.
2. Review and approve the validation policy and its source. Commit this state **only with the owner's explicit authorization**. Use its immutable commit SHA, not `HEAD` or a moving branch name. The owner must supply the trusted SHA independently of the agent that edits the mod.
3. Run a full scan and review critical diagnostics. The full scan can fail due to legacy diagnostics; it must not be incomplete.
4. Generate the candidate initial baseline with an explicit owner action. This scans the trusted commit, not arbitrary working-tree changes.

```powershell
$env:TYRONE_TRUSTED_REF = '<owner-approved immutable commit SHA>'
python -m tools.tyrone_lint --full --json
python -m tools.tyrone_lint --create-baseline --approve-baseline --output .codex/lint/baseline.json
```

5. Review the baseline count, fatal diagnostics and environment metadata. Approve and commit the baseline only after review. Update the external trusted SHA to the new approved commit containing it. Baseline creation refuses to overwrite a file and cannot run with a provisional or incomplete scan. The approval flag records explicit operator intent; it is not an authentication mechanism.

## Daily commands

```powershell
python -m tools.tyrone_lint --diff
python -m tools.tyrone_lint --staged
python -m tools.tyrone_lint --base <commit-or-branch> --json
python -m tools.tyrone_lint --full
python -m tools.tyrone_lint --doctor
python -m unittest discover -s tests/lint -v
```

All comparison modes require the owner-approved SHA via `--trusted-ref` or `TYRONE_TRUSTED_REF`. `--base` additionally compares the working tree against the named commit, which must use the same protected policy and baseline. `--staged` materializes the Git index in a temporary directory, including tracked staged additions and deletions, excluding unstaged edits and untracked files. It does not stage, reset or checkout the user's working tree. It can write temporary Git tree objects. `--diff` includes the full working tree, including untracked game files. Both modes also rescan the approved commit and compare against the original baseline. The runner is read-only except explicitly requested baseline creation, temporary files and Git objects.

Exit codes: `0` pass (or baseline generated), `1` blocking regression, `2` incomplete. No successful result is possible if the real validator fails, the target version differs, the policy differs, or the baseline is incompatible. `--full` retains Phase 6 semantics and reports all diagnostic failures, not just regressions.

## Comparison contract

- `fingerprint_v2` hashes source, rule, relative path, enclosing top-level definition when resolved, normalized message and diagnostic anchor. It excludes line number and severity. Whitespace normalization preserves quoted string content. The original diagnostic and all locations remain available.
- Compare occurrence multisets, not sets. Match highest effective severity first, then native severity, then confidence. Report new, worsened, legacy, improved and fixed occurrences. Block new/worsened effective `error` or `fatal`; warning/tips remain visible but nonblocking. Tiger weak errors are mapped to warnings by Phase 6; fatal always blocks.
- Compare the entire repository. A diagnostic in an untouched caller can be new. A fixed issue in one file cannot cancel an introduced issue in another.
- A rename changes identity by design until a verified move-aware matcher exists. Reformatting or changing the diagnostic anchor/message can also produce a conservative new diagnostic. Review these cases; never silently grant credit across unrelated contexts.
- The original baseline sets a ceiling. The current approved commit sets a ratchet. Once a fix enters the approved commit, its former diagnostic cannot be reintroduced as legacy. To advance the ratchet, the owner advances the independently supplied approved SHA. The tool does not write or shrink the baseline automatically.
- `MASK-001` reports a deleted/renamed same-path vanilla script override. `MASK-002` reports removal of a recognized explicit metadata replace_paths entry. These are conservative review gates, not proof that a particular vanilla definition was restored. Review and approve intended changes before changing policy; do not blanket-ignore masks.

## Provenance and protection

The baseline stores the approved commit/tree, rule and Tiger config hashes, validator binary SHA-256, upstream/target/coverage, full installed vanilla content hash, protected policy hash, fingerprint schema, and diagnostics. The stored content digest detects accidental changes; it is not a signature.

The comparison rejects changes in the protected rule files, baseline, agent conventions, Tiger config, linter source, updater source, tracked vendored source and tests, including untracked additions. Local build artifacts and the build stamp are not tracked as source policy; the binary and relevant stamp fields are bound by the baseline environment. The full vanilla content hash is calculated again after the scan to detect changes. This is intentionally conservative and may be slow on large installations. No unsafe timestamp-only cache is used. Benchmark and optimize only after preserving correctness.

This is not a security sandbox. A process with write access to the checker or permission to choose its own trusted SHA can bypass a local tool. Use an independently owner-controlled approved ref and trusted runner in CI or an owner verification step. Agents must not rewrite the baseline, weaken the checks, alter Tiger suppression rules, or use `#tiger-ignore` without explicit permission. Do not treat already-present inline suppression as audited simply because it is legacy.

## Upgrade and remaining work

A new game version, binary build, protected ruleset or config hash invalidates comparison. Do not refresh the baseline to make errors disappear. A deliberate owner-approved migration must scan the same approved source with the old and new environments, review diagnostic changes and explicitly create a replacement baseline in an audited process. V0.2 intentionally has no automated baseline overwrite or migration command.

The real Phase 6 scan still needs certification. The static check cannot establish runtime behavior, multiplayer correctness or performance. Phase 8 performs contextual AI performance review. Phase 9 integrates trusted-ref management and mandatory checks with agents/CI. Phase 10 performs installation acceptance and an on-request review of ordinary development tasks. No mandatory synthetic AI benchmark. See [evaluation protocol](../docs/evaluation/README.md).

Tests use standard-library Python, real temporary Git repositories, and a subprocess protocol fixture which returns Tiger-shaped JSON. They do not execute the real Rust validator. The POSIX process fixture is skipped on Windows; the actual compiled Tiger integration must be tested there. No real Tyrone baseline has been created.
