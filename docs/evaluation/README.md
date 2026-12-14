# Phase 10 - Installation acceptance and real-use evaluation

Status: protocol prepared; actual deployment and real-use evaluation pending.
Target: Victoria 3 1.15.3, Tyrone MP AIDOCS checkout.

## Purpose

Check that Phases 1 to 9 work together. Then check whether ordinary development requires fewer owner corrections. Optimize the total cost of a correctly completed task, not the token count of a single response.

This phase is a one-time installation acceptance procedure and a later optional owner review. It is not a pre-commit hook, a new linter rule, an MCP tool, a mandatory agent step, a scheduled task, or a recurring AI benchmark. Do not load these documents for normal implementation tasks. Do not add a second agent, automatic telemetry, paid API calls or recurring evaluation jobs.

## Documents

- [Initial acceptance](initial_acceptance.md): executable local checks and deployment gates.
- [Real-use review](real_use_review.md): evaluation after several days of actual work; no synthetic AI benchmark required.
- [Results template](results_template.md): copy outside the protected repository for local notes and the acceptance report.

## Execution order

1. Install all framework policy, including this directory and the eventual Phase 11 instructions, before approving the initial trusted reference. Preserve existing project rules.
2. Complete target-source verification, Tiger migration/build, and the local MCP integration. Run the initial acceptance checks. Mark any missing evidence as NOT RUN or BLOCKED.
3. Obtain the owner's explicit approval of the trusted policy commit and baseline, following the Phase 7 instructions. Finish the baseline-dependent checks. Do not certify provisional Tiger coverage or approve the baseline on the owner's behalf.
4. Use Codex normally for several days (suggested: 3 to 7, or enough ordinary tasks to be useful). The owner can record brief notes about completed tasks and correction requests outside the repository. No extra AI turns are necessary.
5. On request, review those notes and selected actual diffs. Fix demonstrated recurring weaknesses through the appropriate protected resource, with owner approval. Do not automatically rewrite the baseline or policy.

The initial acceptance gates establish tool operation, not game runtime correctness. The real-use review establishes observed outcomes, not a statistically proven improvement. No artificial eight-task benchmark is required.
