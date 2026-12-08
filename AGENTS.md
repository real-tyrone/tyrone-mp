# AGENTS.md — Tyrone MP Official

## Project and instruction hierarchy

- Repository: `real-tyrone/tyrone-mp`. Tyrone MP Official is a multiplayer-focused Victoria 3 overhaul. Target the installed game version specified by the task; the current reference baseline is **1.15.3**.
- **Read `.codex/conventions.md` before editing.** It is the authoritative file-layout, naming and database-entry-mode reference, including category-specific exceptions. It is written in Italian; follow it as written. Read any applicable nested agent instructions and relevant installed Victoria 3 modding skills.
- The current task and its approved specification govern gameplay decisions. Existing repository code establishes implementation, not necessarily design intent. Treat old prompts, chat logs and past commit reports as historical evidence, not fresh authorization.
- If current requirements conflict with earlier designs, follow the latest explicit approval. Flag unresolved conflicts rather than silently deciding gameplay or repository policy.

## Working method and scope

- Inspect the current checkout, relevant existing implementation, callers, dependencies and task attachments before changing anything. Locate definitions by key rather than assuming historical file paths remain valid after restructuring.
- Establish whether each requested fix already exists, is partially implemented, or is missing. Do not redo completed work or repeat previous audits without a concrete reason.
- Respect assignment scope: read-only research stays read-only; a targeted hotfix is not permission for a broad audit, redesign, rebalance or unrelated refactor. Preserve other countries, future updates and teammates' changes.
- For approved implementation assignments, carry the full task through to completion in one session where feasible. Use an internal checklist and phases; do not stop after every phase for approval or ask questions already answered by the specification.
- Do not reopen approved balance values. Resolve routine implementation details using proven patterns; report material ambiguities, unsupported mechanics and necessary deviations. Implement unaffected portions rather than blocking the whole task.
- Be economical with tool calls and context: reuse established research, search targeted files and inspect changed sections. Do not delegate to subagents, external agents or paid services unless explicitly authorized.

## Repository and Git workflow

- Work in the Git checkout, not the user's installed/playable mod directory, unless the task explicitly requests otherwise. Do not synchronize, overwrite, or launch the playable mod by default; the user handles local deployment and testing.
- Check `git status`, branch, remote and current HEAD. Fetch the relevant remote when network access permits; reconcile with the requested baseline and preserve all uncommitted, staged, untracked and stashed work. Do not assume a clean checkout or that `main` has not advanced.
- Follow the requested branch and commit strategy. When a push is explicitly authorized, integrate concurrent changes safely, make a normal non-force push and verify the actual remote SHA. Do not force-push, discard user edits, reset destructively, pop an unrelated stash, or silently resolve conflicting gameplay changes.
- Keep diffs focused. Stage only assignment changes. Use separate logical commits for independent fixes when useful or requested; avoid unnecessary renames, mass formatting and repository-wide reorganization.
- Never assume that authorization to edit files implies authorization to commit, push, publish to Steam Workshop, or synchronize the playable mod. If synchronization is requested, verify file parity and report conflicts instead of blindly overwriting either directory.

## Victoria 3 scripting and compatibility

- Write fractional literals with a leading zero, including negative values such as `-0.025`. Check precision in the target parser and use the closest supported value when rounding is required. Display precision in modifier definitions is independent of parser precision.
- Resolve scripted triggers, effects and script values at each call site, including identifiers assembled from parameters. Enforce gameplay eligibility in GUI availability, AI selection and authoritative execution, and revalidate delayed requests and renewals against current state.
- For obsolete vanilla modifiers, check the version's migration notes and local history for required value conversions and subsequent balance changes. Record exact target-version modifier findings in [.codex/verified_modifiers.md](.codex/verified_modifiers.md). Database registration and tooltip display alone do not establish engine functionality.
- Verify syntax and engine support against the installed target-version vanilla files, documentation/script dumps where available, and functioning mod examples. Use upstream modding digests and relevant integrated-mod changes for version compatibility work. Do not rely on guessed keys or obsolete guides.
- Confirm modifier identifiers, units (flat vs multiplier vs percentage points), valid scope, stacking behavior, caps, sign and functional consumption. A custom `script_only` definition, parser acceptance or a visible tooltip is not proof of an engine effect. Trace scripted consumers when relevant.
- Confirm actual triggers, effects, parameter names, scope transitions and expected types. Use exact law-variant comparisons where required. Verify dynamic keys, tags, state regions, technologies, assets and localization references against actual definitions.
- Guard optional scopes and variables before reading them. Pay special attention to observer mode, no selected target, inactive journal entries, missing rulers/IG leaders, absent countries, empty collections, zero denominators and invalid country/state references. Preserve valid existing paths.
- Follow `.codex/conventions.md` for `REPLACE:`, `INJECT:` and category-specific behavior. In particular, do not use `INJECT:` to append scripted-effect instructions or scripted-trigger conditions. Preserve on-action ordering and native database load semantics. Do not accidentally restore vanilla content previously masked by a whole-file override.
- Keep IDs, event namespaces, parameter contracts and stable references intact wherever possible. Check dependent callers and effective definitions after modifications; distinguish intentional multiple overrides from accidental duplicates.
- Use native initialization, effects and mechanisms where they meet the requirements. Do not compensate for a broken initialization with permanent scripted maintenance or artificial bonuses. If a requested engine operation cannot be verified, report the limitation instead of inventing syntax or silently substituting a different effect.

## Gameplay, historical content and multiplayer balance

- Favor plausible, dynamic alternate history over predetermined outcomes. Preserve meaningful political opposition, prerequisites, strategic choices, regional variants and human agency. Do not guarantee historical outcomes by bypassing mechanics unless explicitly approved.
- Treat multiplayer balance, exploit prevention and late-game performance as core requirements. Judge bonuses against actual country size, population, GDP, revenue, technology, workforce and likely multiplayer timing; do not balance solely around 1936 outcomes.
- Evaluate cumulative rewards, flat versus proportional benefits, funding costs, caps/floors, renewal, repeatability and mutually exclusive bonuses. Avoid free money loops, duplicate modifiers, unlimited stacking and disproportionate benefits from tiny recipients. Use the approved scaling and thresholds rather than imposing new caps.
- Keep AI-only changes AI-only. Preserve human law effects, production methods, requirements, decisions and controls unless changes are explicitly authorized. Distinguish human-controlled, AI-controlled, uncontrolled, subject, overlord and bloc-member cases; they are not interchangeable.
- Preserve player consent and opt-in automation. Never turn peaceful negotiation into automatic forced integration or war without explicit design approval. New automation must respect existing eligibility, affordability, cooldowns and player response choices.

## AI development

- Prefer supported native AI weights, strategies, defines, construction scoring, research priorities and event/button weights over forced actions or new recurring scripts. Reuse existing AI frameworks, including integrated AI systems, rather than adding competing systems.
- Diagnose the actual progression blocker before increasing weights. Trace prerequisites, researched technology, law visibility and political support, agenda filters, affordability, active objectives, timers and whether the AI can execute the button at all. A high weight cannot bypass an unmet condition.
- Design feasible reform sequences: weight required technologies and prerequisite laws when an objective is incomplete; retire objective-specific priorities once satisfied. Account for legitimate alternatives, changes in rank and control, and competing resource commitments.
- Assess AI financial health and marginal costs with verified engine semantics. Account for available workforce, qualifications, construction utilization, input availability, infrastructure, bureaucracy and institution commitments as relevant. Do not confuse unlocked technology with an active production method or assume an unsupported fiscal component.
- Prefer strategic, geographically coherent diplomatic and peace outcomes. Consider claims, homelands, allies' interests, existing and prospective borders, reach, real colonial objectives, remaining points and conflicting demands. Do not hardcode a particular country's territorial outcome unless required by approved design.
- AI mechanics must work without human intervention, but preserve meaningful constraints and alternative paths. Report what the engine controls and distinguish tuning that encourages an outcome from an enforced guarantee.

## Performance and state lifecycle

- **Performance is a release requirement.** Avoid new global country/state scans, nested expensive loops, daily/weekly polling and dynamic simulation calculations in GUI rendering. Reuse existing event-driven hooks, monthly accounting, caches and native AI evaluation where appropriate.
- Reject ineligible candidates before expensive scoring. Cache reusable values at the narrowest safe lifetime; refresh when their dependencies change. Do not cache stale eligibility, costs, connectivity or conflicts across mutations that invalidate them.
- For timed programmes, transactions, journal entries, automation and persistent modifiers, define the full lifecycle: initialization, eligibility, activation, progress, completion, cancellation, expiry, renewal, removal and recovery. Ensure operations are idempotent and stale callbacks cannot affect replacement records.
- Keep one authoritative progress/accounting source where feasible. Prevent double-counting expenses, concurrent commitments, rewards, GDP or preparation time. Revalidate at acceptance/execution, not just when a request or GUI preview is created.
- Handle ownership, rank, subjecthood, bloc affiliation, tag changes, war, player takeover, AI takeover and save/reload wherever relevant. Remove stale modifiers when eligibility ends; avoid duplicate JE instances and confusing an inactive native JE with a missing one.
- Preserve existing save compatibility where feasible. Reconcile old records using verifiable information without resetting durations, granting duplicate rewards or fabricating historical ownership. Explicitly report irrecoverable state or engine limitations.

## GUI, localization and assets

- Whenever an existing gameplay system is expanded, rebalanced or mechanically changed, audit every associated GUI, tooltip, Directory entry, help panel, modifier preview and localization reference. Explicitly verify each supported player perspective. Report static script validation and observed in-game rendering separately.

- Preserve existing team GUI work and functional controls. Inspect current widgets, layouts and working vanilla/mod references before editing. Do not fix a crash by deleting useful gameplay controls or reverting a completed interface redesign; isolate and repair the actual failure.
- Aim for polished, compact, usable journal entries and management interfaces, using the existing Latin American Patronage presentation as a quality reference where appropriate. Reuse native/shared widgets, icons, concepts, tooltips and familiar navigation rather than inventing unsupported syntax.
- Make costs, eligibility, blocked reasons, current status and rewards accessible. Prefer concise descriptions and detailed tooltips over long popup text. Check dynamic flags, native number/currency formatting, alignment, scrolling, empty states, clipping and common UI scales.
- Keep presentation-only work separate from balance changes. Use player-local state for purely visual expansion/filter controls; do not introduce unnecessary synchronized gameplay variables or heavy GUI-time iteration.
- Verify English localization keys, formatting, dynamic expressions, concept IDs, encoding/BOM where required, duplicates, image and texture references, and asset dimensions. A raw internal key is a defect; do not conceal an invalid modifier by merely localizing it.
- For heraldry, prefer existing valid assets and templates. Preserve intended map colors, framing, supporters, distinct government profiles and player customization. Distinguish new-design generation from an actual update to existing designs.

## Validation and runtime restrictions

- **Default to static validation only. Do not launch Victoria 3, use Computer Use or computer-interaction skills, run observer campaigns, manipulate saves, or take game screenshots unless the user explicitly requests that testing.** The user normally performs runtime and multiplayer tests personally. Reading supplied logs/saves and inspecting local game reference files are allowed within task scope.
- Trace reported errors to the real caller/root cause. Compare suspected vanilla errors with the target-version reference before modifying inherited scripts or map assets. Do not claim an issue is vanilla-only without adequate evidence.
- Perform targeted changed-file validation: script structure, supported syntax, scopes, references, duplicate definitions, load order, GUI wiring, localization and assets, plus `git diff --check`. Braces alone are not a sufficient validation method.
- Model relevant scenario/boundary cases, including negative cases, player/AI pairings, simultaneous actions, affordability, expiry and cleanup. Compare protected effects and requirements with the pre-edit baseline. For large assignments, run a regression audit of all affected systems without broad unrelated changes.
- Distinguish static inspection, modeled scenarios, engine startup/parse results, live gameplay, multiplayer synchronization and measured performance. Never report a startup check as a successful gameplay test or a theoretical optimization as a benchmark. Use supplied logs as evidence, not proof of an untested final build.
- Give concrete, prioritized in-game checks the user can perform. Include fresh-start and existing-save cases when applicable, and identify any release-blocking errors separately from nonblocking warnings or balance observations.

## Completion report and changelog

- State what was implemented, what was preserved, relevant files or commit links, and exact AI thresholds or balance changes where needed for developer review.
- Report any assumptions, material decisions, unsupported modifiers/effects, omissions, unresolved defects, validation results and actual test coverage. Clearly distinguish implemented code from approved-but-unimplemented design and verified behavior from expected behavior.
- If authorized Git operations were performed, report commit SHA(s), branch, confirmed remote status and remaining working-tree changes. Never claim a successful push or clean working tree without checking.
- Keep public changelogs concise and player-facing: describe important gameplay, usability and AI improvements, not exhaustive modifier tables or internal technical details. Do not publish anything without authorization.
