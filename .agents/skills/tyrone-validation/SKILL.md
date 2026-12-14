---
name: tyrone-validation
description: "Run mandatory final static validation after game file changes using Tyrone lint, Tiger and legacy baseline regression comparison."
---

# tyrone-validation

Read `tools/README_TYRONE_LINT.md` and `tools/README_TYRONE_BASELINE.md` as needed. Run `git diff --check`; run `python -m tools.tyrone_lint --diff --json` or MCP `validate_repository` then page through regressions. Use `--staged` only when explicitly checking the Git index.
- Use the owner-provided immutable trusted reference. Do not pick a new reference, generate/update baseline, change policies, or suppress reports. All scans are full snapshots; do not filter out errors in unchanged files.
- Fix introduced blocking diagnostics, review relevant warnings, rerun after modifications. Preserve unrelated legacy errors. If Tiger is provisional, baseline missing or validator fails, report incomplete; full scan may help diagnose but is not a substitute.
- Check approved style/examples and cross-file behavior independently of lint. Do not claim success based only on braces or process exit code. Record static checks and remaining runtime tests.
