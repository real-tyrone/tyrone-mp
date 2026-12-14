# 10B - Review real development work

Do not run a mandatory synthetic benchmark, new agents, evaluation prompts after each task, or scheduled collection. Use the installed framework normally. Review after approximately 3 to 7 days, or once a useful sample of actual completed tasks exists. The owner chooses when to request the review. No automatic changes to protected policy.

## Lightweight record

The owner may keep the table in [results_template.md](results_template.md) outside the repository. A single row per completed real implementation request is enough. Include successful tasks with zero corrections, otherwise the denominator is biased. If the owner does not want to record each task, reconstruct a limited sample from available actual conversations and Git evidence when asked. Mark unobserved values unknown. Never infer absence of errors from an absent note. Do not record personal data, secrets, complete prompts or proprietary vanilla source unnecessarily.

Record only owner-visible corrective follow-up requests. A correction is a new user request to fix a missed requirement, wrong behavior, localization defect, convention violation or regression caused by the original implementation. Do not count new feature requests, changed design choices, additional information unavailable at the first attempt, or unrelated requests. Count an agent's autonomous repair before initial delivery as first-pass success if the delivered result meets the requirements. If a task is not yet tested or accepted, mark it pending rather than successful.

Use these tags as needed: `REQ` missed requirement; `SCRIPT` technical error; `LOC` narrative or concept/scope quality; `TIP` tooltip/dynamic value; `GUI` layout/binding; `BAL` approved gameplay or balance deviation; `CONV` naming/structure; `REG` regression; `PERF` suspected performance issue; `OTHER`. A suspected performance issue is not a measured slowdown.

## Review metrics

Report counts and denominators, not just percentages. Use only tasks with a known outcome for first-pass rate; show pending/unknown separately.

- First-pass success = accepted tasks needing zero corrective follow-ups / accepted or failed tasks with known outcome. A failed task is not a first-pass success even if no follow-up was sent.
- Corrective follow-ups per evaluated task = total corrective follow-up prompts / tasks with known correction count.
- Share requiring correction = tasks with at least one corrective follow-up / tasks with known correction count.
- Technical blockers or explicit requirements missed: observed count and evidence, not an estimate.
- Cost and elapsed time: record only if actually available from the client or owner; otherwise unknown. Do not treat number of tool calls, output length or reasoning effort as a credit measurement.
- Optional comparison: use comparable pre-installation real tasks if the owner can supply evidence. Match task complexity and avoid comparing simple text changes against complete new mechanics. If no comparable baseline is available, report absolute observations only, not a claimed improvement.

A small sample is descriptive, not statistically conclusive. An initial target of at least 80% first-pass success is directional; zero newly introduced blocking technical errors, no missed explicit requirements, and no unauthorized changes remain the actual correctness expectations. Do not hide pending failures by removing them from the sample. Do not manufacture a score for narrative quality.

## One review on request

Use the notes, relevant diffs and actual validation evidence. For each recurring or material issue, identify what failed: missing rule, approved rule not consulted, rule too ambiguous, MCP retrieval/freshness error, validator coverage gap, incorrect implementation despite correct guidance, or unavailable runtime evidence. Cite the applicable existing rule/Golden ID and source where possible. Do not turn subjective preferences into deterministic blocking lint checks. Do not add duplicate rules for a problem that is actually routing or evidence retrieval.

Propose the smallest corrective change: strengthen an applicable skill/route, add or revise one Golden example with approval, add a verified pattern, repair a specific deterministic check and regression test, or improve lookup relevance. For a one-off error, a documented correction may be sufficient. Escalate serious correctness or performance regressions even if observed once. Reuse the current tools. Do not run automatic benchmark loops, add recurring AI calls or change baseline/validation policy without owner approval. If policy changes are approved, follow the deliberate Phase 7 migration procedure; do not rewrite the baseline to make errors disappear.

Return a short review: sample and limitations, observed metrics, top repeated issues with evidence, proposed targeted actions, and any owner decision needed. No speculative token savings. Repeat only when the owner requests another review or performs a significant infrastructure upgrade.
