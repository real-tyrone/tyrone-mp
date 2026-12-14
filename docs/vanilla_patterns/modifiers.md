# Modifiers patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-MOD-001: Native timed modifiers and semantic display

**Status:** `API_DOCUMENTED`  
**Rules:** `MOD-LOC-001`, `MOD-LOC-002`, `MOD-LOC-003`, `VAN-LOC-002`, `TIP-LOC-005`

### Syntax evidence

```text
add_modifier # documented for multiple scopes
# Modifier-type definition fields, not a static modifier instance:
decimals = 0
color = neutral
percent = no
```

### Use

Use native modifiers for actual effects. Let modifier type definitions determine the native units, precision, and semantic colors. Keep historical modifier names separate from their numeric effects.

### Checks

- Check modifier identifier and target scope in the target dump.
- Check the actual type definition before selecting sign/color/precision.
- Verify asset paths independently.

### Limits

The add_modifier entry does not show the complete parameter schema. Scaling a JE modifier is a separate unresolved pattern. Do not create a new modifier type only to change existing presentation.

### Sources

- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L330-L333) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)
- [1.15.3: `1.15.3/types/modifier_type_definitions.md`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/types/modifier_type_definitions.md) (blob `b2e62e5567ca93f50c7cbee6af9a3f6fd8f884bb`)
- [1.15.3: `1.15.3/docs/modifiers.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/modifiers.log) (blob `c2539261192e2fd98909a249f08017d45264cfa8`)
