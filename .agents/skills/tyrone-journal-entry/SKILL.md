---
name: tyrone-journal-entry
description: "Create or update journal entries, progress bars, scripted buttons, conditions, JE modifiers and related screens."
---

# tyrone-journal-entry

Read `docs/guides/journal_entry_guide.md` and relevant tooltip sections. Use Golden examples GD-JE, GD-BAR, GD-BTN, GD-INF as appropriate.
- Verify vanilla structure, lifecycle and actual execution scope. Separate visible and possible conditions. Disabled actions remain visible unless a mutually exclusive path makes them irrelevant. Use native triggers/effects, shared cooldown only in hover, and no duplicate effect preview.
- Prefer concise historical JE text, native bars and modifier displays. Use secondary factor tooltips for non-obvious drift. Show inactive potential factors separately; omit duplicate headings/descriptions. Do not add a custom GUI if native components suffice.
- Review completion/failure, eligibility, scope changes, AI and save/reload; audit all dependent buttons, events, scripted values and loc. Load tyrone-gui only for GUI work. Run final validation.
