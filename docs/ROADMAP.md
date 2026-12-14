# Tyrone MP AI Development Framework - Roadmap

Date: 2026-12-14. Target Victoria 3: 1.15.3.
Repository: https://github.com/real-tyrone/tyrone-mp
Working checkout: `C:\Users\goria\Documents\Paradox Interactive\Victoria 3\mod\tyrone-mp-AIDOCS`.
Vanilla installation: `F:\SteamLibrary\steamapps\common\Victoria 3\game`.

This is the current implementation index. Links resolve inside the complete framework bundle. Earlier ZIP versions are historical; use the consolidated versions below. Do not touch the playable mod, launch Victoria 3, commit or push without explicit user authorization.

| Phase | Status | Current source or deliverable |
| --- | --- | --- |
| 1. Initial Documentation | Complete, superseded by V3 | [Guides index](guides/README.md) |
| 2. Grill Me | 57 approved decisions | [Decision register](guides/decision_register.md) |
| 3. Documentation Consolidation | Complete | [Guides V3](guides/README.md) |
| 4. Golden Dataset | 18 approved examples in 10 categories | [Golden Dataset index](golden_dataset/README.md) |
| 5. Vanilla Pattern Library | V0.1 prepared: 19 patterns, 12 unresolved research items; target-source verification pending | [Pattern index](vanilla_patterns/README.md), [unresolved patterns](vanilla_patterns/unresolved_patterns.md) |
| 6. Deterministic Linter + Tiger | Python integration implemented; Rust source import, 1.15.3 migration, compilation and real scan remain pending | [Linter instructions](../tools/README_TYRONE_LINT.md), [updater](../tools/tiger_updater/__main__.py), [rules](../.codex/lint/rules.json) |
| 7. Legacy Baseline & Diff | Implementation and fixture tests complete; owner-approved real baseline remains pending | [Baseline instructions](../tools/README_TYRONE_BASELINE.md), [engine](../tools/tyrone_lint/baseline.py), [tests](../tests/lint/test_baseline.py) |
| 8. AI Performance Reviewer | Prompt complete; final agent integration pending | [Final reviewer prompt](guides/performance_review_guide.md) |
| 9. Agent, Skills & MCP Integration | V0.3 implemented; local policy migration, index and real Codex/Tiger integration pending | [Integration guide](../tools/README_TYRONE_MCP.md), [router](../.codex/AGENTS.router.md), [skills](../.agents/skills/), [MCP](../tools/tyrone_mcp/), [tests](../tests/mcp/) |
| 10. Testing & Evaluation | Protocol prepared; actual local acceptance and real-use review pending | [Evaluation index](evaluation/README.md), [initial acceptance](evaluation/initial_acceptance.md), [real-use review](evaluation/real_use_review.md) |
| 11. Master Implementation Prompt | Prepared; local execution and acceptance pending | [Master prompt](MASTER_IMPLEMENTATION_PROMPT.md), [installation](INSTALLATION.md) |

## Approved principles

Use exact target-version vanilla references. Do not invent syntax. The Golden Dataset is a style reference, not a certificate of game compatibility. Use native concepts, dynamic scopes, tooltips and effects when applicable. Keep user-approved balance and gameplay decisions intact. Use deterministic linting for objective violations and contextual AI review for performance and narrative quality. Preserve legacy debt without allowing regressions. Use no external LLM APIs for the deterministic linter.

## Local completion order

1. Extract the current bundle into the AIDOCS checkout. Review existing files and preserve uncommitted changes. Do not overwrite later independent work blindly.
2. Complete Phase 5 against installed vanilla 1.15.3. Record exact paths, scope/formatter evidence, and unresolved runtime questions.
3. Complete Phase 6: import the pinned Tiger source into `tools/tiger/` using the updater, finish semantic migration, compile Rust, test the real validator, and review project rule coverage. Preserve upstream GPL licensing and source attribution. No separate fork is needed. Do not mark coverage verified without evidence.
4. Complete Phase 7: use the compiled and certified validator on an owner-approved Git commit; review the candidate baseline, approve its creation/commit, then exercise the full, diff, staged and branch comparison modes. Do not baseline incomplete scans or automatically suppress new diagnostics.
5. Phase 9: follow [integration guide](../tools/README_TYRONE_MCP.md), preserve existing AGENTS.md, merge configuration, index local sources, verify live Codex tool/skill discovery. The performance review prompt is final-only. **Complete this protected-policy integration (and any Phase 10 changes) before Phase 7 initial baseline approval**; install the complete policy before taking its hash. Then run Phase 10A installation acceptance with real repository tests. Phase 10B uses ordinary development after installation, on owner request; no mandatory AI benchmark. Keep owner approval gates and static-only game validation.
6. Produce the final completion report with test evidence, files changed, unresolved limits and explicit approval requirements. Do not claim completion for steps that were not executed.

## Verification as of this package

- Guides V3 and 18 approved Golden Dataset records are included.
- Vanilla Pattern Library V0.1 is included; historical references and 1.15.3 API documentation are not runtime verification.
- Phase 6: existing 13 Python tests passed. Real Tiger build and semantic certification have not run here.
- Phase 7: 30 additional Python tests passed, including real temporary Git repository tests and a Tiger JSON subprocess fixture. Total: 43 passing tests. No real Tiger executable or actual Tyrone baseline was used.
- Phase 8: the canonical standalone performance-review prompt is included. It replaces the shorter Phase 1 guide at the same path. It is a read-only, end-of-task AI review, not a deterministic linter or measured profiler. Agent activation and evaluation on actual tasks remain pending.
- No changes were made to the remote repository, playable mod or user's local checkout.

- Phase 9: concise router, seven skills, local incremental SQLite index and nine bounded MCP tools implemented. 43 existing linter tests plus 18 new integration tests passed (61 total). Actual documentation smoke index: 18 golden records, 19 pattern records and 58 rule sections. [Test report](phase9_test_report.txt). No live Codex, actual Tyrone/vanilla index or real Tiger scan has been exercised here. Preserve original AGENTS.md and merge configuration on the local checkout.

- Phase 10: installation acceptance protocol, minimal optional owner record and on-request real-use review are included. No hook, runtime tool, automatic collection or additional AI calls were added. Local acceptance and real-use results remain unmeasured.
- Phase 10 package regression test: 43 lint and 18 MCP tests passed (61 total). [Report](phase10_test_report.txt).

- Phase 11: final integrated archive, manifest, installation instructions and master execution prompt. Added protection for evaluation and installation documents before real baseline generation; regression test included. The installation still requires target-source research, Rust migration, compilation, real validation, live Codex integration and owner approval of the trusted baseline. No separate fork, remote changes or playable mod changes have been performed.
- Phase 11 package regression tests: 44 lint and 18 MCP tests passed (62 total). [Report](phase11_test_report.txt). These are local Python fixture/protocol tests, not actual Tiger or Codex acceptance.
