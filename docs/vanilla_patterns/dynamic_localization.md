# Dynamic Localization patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-DYN-001: Country and capital references

**Status:** `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE`  
**Rules:** `DYN-LOC-001`, `DYN-LOC-002`, `EVT-LOC-006`

### Syntax evidence

```text
[ROOT.GetCountry.GetName]
[SCOPE.sCountry('alaska_buyer').GetName]
[SCOPE.sCountry('alaska_buyer').GetCapital.GetCityHubName]
```

### Use

Resolve names from the game state instead of hardcoding historical names. Save the correct country or state before the localization runs.

### Checks

- Verify the caller provides ROOT and the named scope.
- Check country and capital existence at evaluation time.
- Use unformatted names only when the text must not contain links or other formatting.

### Limits

The constituent functions exist in the 1.15.3 dump. The complete historical chains are not runtime tested in 1.15.3.

### Sources

- [1.9.0: `game/localization/english/content_1_l_english.yml`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/localization/english/content_1_l_english.yml#L63-L66) (blob `b35e52e44d1eced38297db28e34e30150e6d3f69`)
- [1.9.0: `game/localization/english/content_1_l_english.yml`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/localization/english/content_1_l_english.yml#L1151-L1153) (blob `b35e52e44d1eced38297db28e34e30150e6d3f69`)
- [1.15.3: `1.15.3/docs/data_types_script.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_script.txt#L810) (blob `2c0e8b7fc3e821ac672315a6ed6a816fbe54e4ce`)
- [1.15.3: `1.15.3/docs/data_types_script.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_script.txt#L1636) (blob `2c0e8b7fc3e821ac672315a6ed6a816fbe54e4ce`)
- [1.15.3: `1.15.3/docs/data_types_uncategorized.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_uncategorized.txt#L25911) (blob `0e8cb62636aee5d97bb2bf1b747465744ecd3b15`)
- [1.15.3: `1.15.3/docs/data_types_uncategorized.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_uncategorized.txt#L29421-L29453) (blob `0e8cb62636aee5d97bb2bf1b747465744ecd3b15`)
- [1.15.3: `1.15.3/docs/data_types_uncategorized.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_uncategorized.txt#L77903) (blob `0e8cb62636aee5d97bb2bf1b747465744ecd3b15`)

## VP-DYN-002: Character validity and fallback

**Status:** `API_DOCUMENTED`  
**Rules:** `DYN-LOC-001`, `DYN-LOC-002`, `DYN-LOC-003`

### Syntax evidence

```text
Character.IsValid -> bool
Character.GetLastName -> CString
SelectLocalization( Arg0, Arg1, Arg2 )
```

### Use

Check validity before displaying a character. Select a grammatical fallback when the character is unavailable. Reuse an existing custom-localization function first.

### Checks

- Check whether the evaluation context can safely resolve the optional character.
- Verify the argument contract and branch evaluation of SelectLocalization in a local example.
- Test both valid and invalid character cases.

### Limits

Only function presence is established here. Do not claim that a nested getter or SelectLocalization call is safe for an absent scope without local evidence.

### Sources

- [1.15.3: `1.15.3/docs/data_types_uncategorized.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_uncategorized.txt#L21160) (blob `0e8cb62636aee5d97bb2bf1b747465744ecd3b15`)
- [1.15.3: `1.15.3/docs/data_types_uncategorized.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_uncategorized.txt#L21616) (blob `0e8cb62636aee5d97bb2bf1b747465744ecd3b15`)
- [1.15.3: `1.15.3/docs/data_types_common.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_common.txt) (blob `e0b0f2d605055a57d0a49a97c20ea4fc4213b3d9`)

## VP-DYN-003: Expose a script value and calculation description

**Status:** `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE`  
**Rules:** `DYN-LOC-004`, `DYN-LOC-005`, `BAR-LOC-002`, `TIP-LOC-006`

### Syntax evidence

```text
[SCOPE.ScriptValue('variable_princely_state_liberty_desire_change')]
[SCOPE.GetScriptValueDesc('variable_princely_state_liberty_desire_change')]
```

### Use

Use one script value for the calculation and its presentation. Inspect the description output before using it as a breakdown. In a factor tooltip, add source values, coefficients, conditions, limits, and result if the engine does not expose them.

### Checks

- Verify scope and script-value key.
- Check the numeric formatter and unit.
- Compare rendered output with actual calculation at zero, threshold, normal, and capped values.
- Do not assume GetScriptValueDesc creates a nested hover by itself.

### Limits

Historical vanilla uses both functions in the same tooltip. The target dump confirms both functions. The secondary-hover wrapper and the completeness of the generated formula remain unverified.

### Sources

- [1.9.0: `game/localization/english/ip2_04_l_english.yml`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/localization/english/ip2_04_l_english.yml#L95) (blob `21155df9afa6c64fc7b1a1b639738931ef5c3148`)
- [1.15.3: `1.15.3/docs/data_types_script.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_script.txt#L1326-L1353) (blob `2c0e8b7fc3e821ac672315a6ed6a816fbe54e4ce`)
- [1.15.3: `1.15.3/docs/data_types_script.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_script.txt#L2194-L2209) (blob `2c0e8b7fc3e821ac672315a6ed6a816fbe54e4ce`)

## VP-DYN-004: Saved numeric scopes and variable getters

**Status:** `API_DOCUMENTED`  
**Rules:** `DYN-LOC-004`, `DYN-LOC-003`

### Syntax evidence

```text
save_scope_value_as = { name = <name> value = <value> }
save_temporary_scope_value_as = { name = <name> value = <value> }
Scope.GetVariable( Arg0 ) -> Scope
Scope.GetValue -> CFixedPoint
TopScope.GetValue( Arg0 ) -> CFixedPoint
```

### Use

Choose a value lifetime that matches evaluation. Prefer direct script-value access if it avoids persistent state.

### Checks

- Check the scope type and the lifetime of a saved value.
- Verify visibility from the actual tooltip call site, not only from execution.
- Do not add persistent variables solely for presentation without justification.

### Limits

Temporary scopes are documented as limited to the same effect. This does not establish access from an unrelated GUI evaluation. Angle-bracket placeholders are not executable code.

### Sources

- [1.15.3: `1.15.3/docs/effects.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log#L42127-L42145) (blob `349e3d5c78d7cde26228a5ed3f65969f9b7ef43c`)
- [1.15.3: `1.15.3/docs/data_types_script.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_script.txt#L1266) (blob `2c0e8b7fc3e821ac672315a6ed6a816fbe54e4ce`)
- [1.15.3: `1.15.3/docs/data_types_script.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_script.txt#L1332) (blob `2c0e8b7fc3e821ac672315a6ed6a816fbe54e4ce`)
- [1.15.3: `1.15.3/docs/data_types_script.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_script.txt#L2200) (blob `2c0e8b7fc3e821ac672315a6ed6a816fbe54e4ce`)

## VP-DYN-005: Custom localization registry

**Status:** `API_DOCUMENTED`  
**Rules:** `DYN-LOC-001`, `DYN-LOC-002`, `DYN-LOC-003`

### Syntax evidence

```text
great_game_victory_caucasus
Scope: country
Random Valid: no
```

### Use

Inspect existing registered custom localization before defining a new function. Use the registry to identify the accepted scope and existing entry names.

### Checks

- Read the actual definition and localization entries.
- Check that the fallback branch is valid.
- Do not infer trigger order or getter syntax from the registry alone.

### Limits

Registry output is not the definition syntax.

### Sources

- [1.15.3: `1.15.3/docs/custom_localization.log`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/custom_localization.log#L1-L14) (blob `3dd83bcac4995b0d2b5d14897d873a45aa95aeae`)
