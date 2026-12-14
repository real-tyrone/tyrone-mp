# Events patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-EVT-001: Conditional triggers and effects

**Status:** `API_DOCUMENTED`  
**Rules:** `EVT-LOC-007`, `TIP-LOC-003`

### Syntax evidence

```text
trigger_if = { limit = { <display_triggers> } <triggers> }
if = { limit = { <triggers> } <effects> }
```

### Use

Use native conditional constructs. Verify tooltip output for active and inactive branches before adding custom text.

### Checks

- Keep conditions and effect order identical.
- Test both branch outcomes.
- Do not show inactive effects as guaranteed.

### Limits

Execution semantics are documented. Exact tooltip behavior depends on context and must be inspected in the game.

### Sources

- [1.15.3: `1.15.3/docs/triggers.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/triggers.log#L17727-L17730) (blob `c5c948deb581c9306f092e1445fbadd20b4a9c99`)
- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L12095-L12098) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)

## VP-EVT-002: Weighted random effects

**Status:** `API_DOCUMENTED`  
**Rules:** `EVT-LOC-008`, `EVT-LOC-009`

### Syntax evidence

```text
random_list = {
    70 = { <effects> }
    30 = { <effects> }
}
```

### Use

Use a weighted random list. Prefer the engine display of chance and effects. Do not hardcode percentages when trigger eligibility or weight modifiers can change them.

### Checks

- Verify active branches and dynamic weights.
- Check native preview in the actual event.
- Do not claim that event chain effects are automatically expanded.

### Limits

The shown weights are illustrative. Target API documents conditional branches and weight modifiers, not all rendering details.

### Sources

- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L32648-L32665) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)

## VP-EVT-003: Trigger subsequent event and preserve scopes

**Status:** `API_DOCUMENTED`  
**Rules:** `EVT-LOC-009`, `DYN-LOC-002`

### Syntax evidence

```text
save_scope_as = <name>
trigger_event = { id = <event_id> days = <delay> }
```

### Use

Save required event-chain scopes before use. Use a native event effect. Build a preview of later consequences only when verified and maintainable.

### Checks

- Check target event, caller, saved scope lifetime, and delayed event behavior.
- Do not show a possible consequence as guaranteed.
- Do not execute the later effect just to create its preview.

### Limits

The target API documents the calls, not a general-purpose extended preview solution.

### Sources

- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L42127-L42135) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)
- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L42744-L42748) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)
