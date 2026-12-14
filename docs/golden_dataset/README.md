# Tyrone MP Golden Dataset

Revision: 1.0, 2026-12-14. Target reference: Victoria 3 1.15.3.

Status: 18 owner-approved examples in 10 categories. Approval applies to presentation and localization behavior. It does not approve the example balance or certify syntax, assets, scope availability, native rendering or runtime behavior.

## Use

1. Read the applicable rules in [the guides](../guides/README.md).
2. Select examples by category or rule ID.
3. Compare the negative example with the golden example.
4. Apply the acceptance checks to new or changed content.
5. Find a verified technical pattern in the target version. Do not copy illustrative syntax as if verified.
6. Report unresolved limitations. Do not change balance or unrelated legacy content to match an example.

The Markdown files are static transcriptions of the approved interactive reviews. They preserve the intended prose, values, hierarchy and hover behavior. Repeated UI demonstrations are consolidated. Some negative examples are summarized rather than quoted verbatim. Square-bracket descriptions and brace-delimited values are display annotations, not game syntax. Icon names are thematic requirements, not asset identifiers. The JSONL file is a generated machine-readable representation of the same records, not a separate policy source. Keep both representations synchronized.

Do not treat subjective prose quality as a blocking deterministic lint rule. Use this dataset for retrieval, review and regression tests of presentation decisions. Use the future verified Pattern Library for technical syntax.

## Revision precedence

- GD-BTN-002 Revision 2: Shared cooldown duration appears only in the button hover or Desc. Reuse the shared concept. Do not add a separate GUI label. Native individual cooldown behavior is unchanged.
- GD-EVT-002 Revision 1: Actively seek natural concept links and dynamic scopes in narrative descriptions. Do not force links or link flavor.
- GD-INF-001 Revision 1: Every non-obvious progress factor requires a secondary calculation hover. A generic concept does not replace it.

These decisions supersede conflicting initial interview wording. See the [decision register](../guides/decision_register.md).

## Index

| ID | Category | Example | Revision | Technical status |
|---|---|---|---:|---|
| [GD-JE-001](GD-JE-001.md) | journal_entries | The German Question | 0 | Pending verification |
| [GD-JE-002](GD-JE-002.md) | journal_entries | The Danubian Federation | 0 | Pending verification |
| [GD-BAR-001](GD-BAR-001.md) | progress_bars | The Baby Boom | 0 | Pending verification |
| [GD-BAR-002](GD-BAR-002.md) | progress_bars | Scaled modifiers | 0 | Pending verification |
| [GD-BTN-001](GD-BTN-001.md) | scripted_buttons | Mining exemptions | 0 | Pending verification |
| [GD-BTN-002](GD-BTN-002.md) | scripted_buttons | Shared policy cooldown | 2 | Pending verification |
| [GD-EVT-001](GD-EVT-001.md) | events | The Question of Working Hours | 0 | Pending verification |
| [GD-EVT-002](GD-EVT-002.md) | events | The Electrification of the Cities | 1 | Pending verification |
| [GD-EVT-003](GD-EVT-003.md) | events | The Railway Concessions | 0 | Pending verification |
| [GD-MOD-001](GD-MOD-001.md) | modifiers | Historical modifier naming | 0 | Pending verification |
| [GD-CON-001](GD-CON-001.md) | game_concepts | Consumer Infrastructure | 0 | Pending verification |
| [GD-CON-002](GD-CON-002.md) | game_concepts | Concept necessity and reuse | 0 | Pending verification |
| [GD-TIP-001](GD-TIP-001.md) | tooltips | Custom trigger and effect formatting | 0 | Pending verification |
| [GD-TIP-002](GD-TIP-002.md) | tooltips | Multiple scope effects | 0 | Pending verification |
| [GD-DYN-001](GD-DYN-001.md) | dynamic_localization | Dynamic scopes and narrative fallbacks | 0 | Pending verification |
| [GD-DYN-002](GD-DYN-002.md) | dynamic_localization | Balance synchronization | 0 | Pending verification |
| [GD-INF-001](GD-INF-001.md) | information_hierarchy | Complete journal entry layout | 1 | Pending verification |
| [GD-VAN-001](GD-VAN-001.md) | vanilla_formatting | Native formatting and terminology | 0 | Pending verification |
