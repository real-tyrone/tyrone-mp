# Scripting best practices

Status: existing technical procedure, with consolidated localization references. Read AGENTS.md for the full repository policy.

## 1. Verify the target version

Check the installed game version. Read the relevant vanilla implementation and script documentation. Verify each trigger, effect, scope, parameter, type and modifier. Do not assume a visible modifier changes the simulation. Check the unit, sign, stacking and actual consumer of the modifier. Record verified modifier findings in `.codex/verified_modifiers.md` as required by AGENTS.md.

## 2. Keep the effective definition

Read `.codex/conventions.md` before you add an override. Check the vanilla database for the key. Use `REPLACE:` for full replacements where the category supports it and repository policy requires it. Preserve valid existing `INJECT:` or `*_OR_CREATE` operations. Do not use `INJECT:` to append scripted-effect instructions or scripted-trigger conditions. Do not apply entry modes to events, defines or categories with special rules without evidence.

Preserve repeated operations on a key when they are intentional. Check the effective load order. Check that a renamed whole-file override does not restore previously masked vanilla content.

## 3. Use helpers with care

Use an existing helper if it has the correct scope and behavior. Use a shared parameterized helper when it makes a repeated implementation easier to maintain. Check each parameter at its actual use site. Do not assume a textual parameter evaluates in the caller's scope. Keep helper scope contracts clear. Do not extract independent balance values only because their numbers match.

## 4. Check values and scopes

Use a leading zero in fractional literals. Check the expected duration unit before you pass a script value. Check that a duration constant and its receiving field use the same unit. Check whether a field accepts a computed value before you use one. Use the installed vanilla examples and docs as evidence. Do not import engine claims from another mod without verification.

Expose custom mechanical numerical values from the same source used by execution (DYN-LOC-004). Verify the localization evaluation context. Do not create unnecessary persistent variables. Check optional scopes and missing values where relevant. Check the real eligibility at the point of execution. Preserve existing human and AI distinctions. Do not change gameplay behavior to make the implementation simpler. Do not reorder execution for display (INF-LOC-004). Follow VAN-LOC-005 when syntax is unverified.

## 5. Review and test

Read the diff. Check syntax, dependencies, references, localization, GUI and asset wiring as applicable. Use existing validators if available. Report tool coverage and warnings accurately. Do not report a brace count as complete script validation. Run `git diff --check` when a Git checkout is available.

Do not launch Victoria 3 unless the user authorizes it. Do not claim a startup check proves gameplay, multiplayer compatibility or performance. Provide targeted test cases for the user when runtime verification is necessary.
