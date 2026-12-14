# Tyrone MP development guides

Revision: 3.0, 2026-12-14. Target reference: Victoria 3 1.15.3.

Status: consolidated owner-approved localization decisions (Grill Me Q01-Q57 and Golden Dataset revisions). Technical examples remain subject to target-version verification. Other repository policies retain their existing status.

## Start here

1. Read `/AGENTS.md` and `/.codex/conventions.md` in the current repository.
2. Identify the target game version and the task scope.
3. Read the applicable guides in the table below. Read matching [Golden Dataset](../golden_dataset/README.md) examples for localization and display tasks.
4. Check the relevant vanilla implementation and current Tyrone code.
5. Apply the required rules. Record any unresolved technical limitation.
6. Review the changed content. Report the checks that you performed.

| Task | Read |
|---|---|
| Write or edit localization | [Localization](localization_style_guide.md), [Tooltips](tooltip_style_guide.md) |
| Create or change a journal entry, bar or button | [Journal entries](journal_entry_guide.md), [Localization](localization_style_guide.md), [Tooltips](tooltip_style_guide.md), [GUI](gui_style_guide.md) if applicable |
| Create or change an event | [Events](event_creation_guide.md), [Event text guarantees](event_text_guarantees.md), [Localization](localization_style_guide.md), [Tooltips](tooltip_style_guide.md) |
| Edit GUI or data bindings | [GUI](gui_style_guide.md), [Tooltips](tooltip_style_guide.md), [Vanilla patterns](vanilla_pattern_guide.md) |
| Change scripts or file layout | [Code standards](code_standards.md), [Scripting](scripting_best_practices.md), [Vanilla patterns](vanilla_pattern_guide.md) |
| Review performance | [Performance review](performance_review_guide.md) |
| Audit an owner decision | [Decision register](decision_register.md) |

## Rule precedence

1. Follow repository policy for file layout, engine constraints, permissions and verification. Do not ignore a conflict with that policy.
2. Follow explicit user instructions for the current task. Report any conflict with repository policy. Do not change global conventions without authorization.
3. Preserve supported native behavior and native display. Do not replace native output to enforce a custom formatting rule.
4. Apply the rule for the specific text or widget type before a general presentation rule.
5. Apply general localization and presentation rules to remaining cases.

If a required result has no verified implementation, follow VAN-LOC-005. Do not silently drop a requirement. Do not guess syntax.

## Rule status

- **Required**: apply to new or changed content in the authorized task scope.
- **Default**: apply unless the rule specifies an exception or the owner authorizes a change.
- **Guidance**: use for subjective review. Do not enforce as a deterministic lint gate.
- **Review**: not yet approved. Do not enforce or apply to legacy content.

The numbered localization rules in these guides implement the approved interview decisions. Approximate word counts are guidance, not lint limits. Technical procedures do not establish that a specific syntax works. Examples are illustrative unless an evidence record states otherwise.

Do not rewrite unrelated legacy content. Do not rename or reformat files solely to satisfy these guides. Read the whole codebase when a check needs complete definitions. Apply lint gates only to new or worsened violations.

## Instruction language

Use controlled English based on ASD-STE100 principles. Use direct commands. Use short sentences. Use one action per sentence where practical. Use consistent terms. Keep game identifiers exact. State conditions and exceptions explicitly. Do not apply controlled-language restrictions to historical game prose.

This is an ASD-STE100-inspired project profile, not formal certification. See https://www.asd-ste100.org/STE_faq.html.

## Source and revision

See [sources and license](sources_and_license.md) for attribution and the historical repository reference. See the [decision register](decision_register.md) for the trace from the interview to the active rules. The [Golden Dataset](../golden_dataset/README.md) contains 18 owner-approved presentation examples. The verified Pattern Library, linter, baseline and agent integration remain separate future deliverables. These guides do not install them.
