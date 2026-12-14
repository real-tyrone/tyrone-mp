# Iterators patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-SCOPE-001: Filter a percentage of eligible states

**Status:** `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE`  
**Rules:** `JE-LOC-006`, `TIP-LOC-003`

### Syntax evidence

```text
any_scope_state = {
    filter = { is_incorporated = yes }
    average_sol >= 15
    percent > 0.5
}
```

### Use

Use a filtered state iterator when the requirement applies to a proportion of a defined set of states. Preserve native output unless it is inadequate.

### Checks

- Verify filter support in target sources.
- Check whether the denominator is states or population.
- Test empty eligible sets and threshold boundary.

### Limits

The target dump documents any_scope_state and percent, but the displayed signature does not establish filter behavior. The full historical filter pattern is not a target-verified population-weighted calculation.

### Sources

- [1.9.0: `game/common/journal_entries/00_belle_epoque.txt`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/common/journal_entries/00_belle_epoque.txt#L15-L24) (blob `63c800f3a69df7e980445b92d5232ef43a894e45`)
- [1.15.3: `1.15.3/docs/triggers.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/triggers.log#L4866-L4872) (blob `c5c948deb581c9306f092e1445fbadd20b4a9c99`)

## VP-SCOPE-002: Apply an effect to eligible states

**Status:** `API_DOCUMENTED`  
**Rules:** `TIP-LOC-003`, `INF-LOC-004`

### Syntax evidence

```text
every_scope_state = {
    limit = { <triggers> }
    <effects>
}
```

### Use

Apply identical effects to the selected states. If native tooltip grouping is inadequate for a large set, use the same selection logic for any replacement display.

### Checks

- Preserve all relevant conditions.
- Keep different outcomes distinct.
- Check the affected list and count against actual execution.

### Limits

The API is documented. Dynamic compact list hover and exact grouping are separate unresolved presentation tasks.

### Sources

- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L5863-L5868) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)
