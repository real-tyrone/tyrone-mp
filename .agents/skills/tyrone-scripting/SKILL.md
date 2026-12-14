---
name: tyrone-scripting
description: "Implement or repair Victoria 3 gameplay, script values, effects, triggers, on_actions, modifiers and mechanics."
---

# tyrone-scripting

Read `.codex/conventions.md`, `docs/guides/scripting_best_practices.md` and relevant sections of `docs/guides/code_standards.md`. For modifiers read `.codex/verified_modifiers.md`.
- Find the existing definition and callers before adding new code. Use MCP `lookup_definition`, `lookup_api`, `find_references` and `search_examples`, or local search. Inspect exact target-version vanilla examples, including argument and scope transitions.
- Prefer native systems; keep one authoritative mechanical value; validate actual execution, not just display. Preserve AI and player paths, initialization, expiry, recovery, save compatibility and ordered overrides. Guard optional scopes and zero denominators. Do not change approved balance or invent modifiers.
- Inspect affected localization, GUI and events; load their skills when needed. Test relevant positive, negative and boundary cases statically. Complete with tyrone-validation.
