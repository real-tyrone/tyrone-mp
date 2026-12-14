# Localization patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-LOC-001: Reuse native modifier labels

**Status:** `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE`  
**Rules:** `VAN-LOC-001`, `VAN-LOC-004`

### Syntax evidence

```text
# Reference key (historical snapshot)
country_authority_mult:2 "@aut![Nbsp][concept_authority]"
# Tyrone use: localization key substitution (candidate)
tyr_example_authority: "$country_authority_mult$"
```

### Use

Reuse the existing label if the meaning, unit, icon, and grammatical role match. Do not copy the whole label into another key.

### Checks

- Check the current English key before use.
- Check whether the calling context already supplies the icon or value.

### Limits

The target dump confirms the modifier identifier, not the current English localization string. The substitution is a candidate, not an observed full target implementation.

### Sources

- [1.9.0: `game/localization/english/modifiers_l_english.yml`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/localization/english/modifiers_l_english.yml) (blob `b9d3d041f3c58614f1a741f1b66dfd4710e22067`)
- [1.15.3: `1.15.3/docs/modifiers.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/modifiers.log#L419) (blob `c2539261192e2fd98909a249f08017d45264cfa8`)
- [1.15.3: `1.15.3/docs/data_types_common.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_common.txt) (blob `e0b0f2d605055a57d0a49a97c20ea4fc4213b3d9`)

## VP-LOC-002: Concepts, alternate labels, numeric formatting

**Status:** `HISTORICAL_REFERENCE`  
**Rules:** `VAN-LOC-002`, `VAN-LOC-003`, `CON-LOC-004`, `TIP-LOC-005`

### Syntax evidence

```text
[concept_turmoil]
[Concept('concept_state', '$concept_states$')]
#v [JournalEntry.GetCurrentBarProgress(ScriptedProgressBar.Self)|%]#!
```

### Use

Use a direct concept link when the default label fits. Use the alternate-label form when the grammar needs a different label. Use a numeric formatter only after checking its unit and the returned value.

### Checks

- Check both localization keys.
- Check whether input is a fraction or a percentage.
- Do not use the historical formatting expression outside its JE/Bar context.

### Limits

Exact combined syntax comes from 1.9.0. Not a complete list of supported tags. Do not infer the meaning of arbitrary formatter suffixes.

### Sources

- [1.9.0: `game/localization/english/content_1_l_english.yml`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/localization/english/content_1_l_english.yml#L419-L420) (blob `b35e52e44d1eced38297db28e34e30150e6d3f69`)
- [1.15.3: `1.15.3/docs/data_types_uncategorized.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_uncategorized.txt#L48795) (blob `0e8cb62636aee5d97bb2bf1b747465744ecd3b15`)
