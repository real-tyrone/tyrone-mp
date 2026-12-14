# Tooltips patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-TIP-001: Custom trigger tooltip

**Status:** `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE`  
**Rules:** `TIP-LOC-002`, `INF-LOC-001`

### Syntax evidence

```text
custom_tooltip = {
    text = <localization_key>
    <trigger>
}
```

### Use

Use this trigger wrapper when native trigger text is not adequate. The wrapper replaces enclosed trigger tooltips. Include the real requirement and current value using verified dynamic localization.

### Checks

- Prefer native trigger text where sufficient.
- Ensure the enclosed trigger is the actual condition.
- Test fulfilled and unfulfilled states.

### Limits

Placeholders require substitution. A tooltip wrapper does not implement the desired dynamic values by itself.

### Sources

- [1.15.3: `1.15.3/docs/triggers.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/triggers.log#L12177-L12184) (blob `c5c948deb581c9306f092e1445fbadd20b4a9c99`)
- [1.9.0: `game/common/journal_entries/00_belle_epoque.txt`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/common/journal_entries/00_belle_epoque.txt#L13-L24) (blob `63c800f3a69df7e980445b92d5232ef43a894e45`)

## VP-TIP-002: Custom effect tooltip and hidden internal effects

**Status:** `API_DOCUMENTED`  
**Rules:** `BTN-LOC-006`, `EVT-LOC-007`, `INF-LOC-004`

### Syntax evidence

```text
custom_tooltip = <localization_key>
custom_tooltip = { text = <localization_key> <hidden_effects> }
hidden_effect = { <effects> }
```

### Use

Expose custom effects that have no native display. Hide only internal implementation details, or effects already represented accurately by a replacement tooltip. Preserve other native effects.

### Checks

- Check execution and tooltip match.
- Do not hide player-relevant costs or conditions.
- Do not duplicate native effects.
- Preserve effect order.

### Limits

Effect custom_tooltip is different from trigger custom_tooltip. Do not treat either placeholder example as a complete executable effect.

### Sources

- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L1176-L1184) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)
- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L12090-L12098) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)
