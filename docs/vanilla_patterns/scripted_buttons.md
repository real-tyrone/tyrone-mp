# Scripted Buttons patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-BTN-001: Separate visibility, availability, selection, and cooldown

**Status:** `HISTORICAL_REFERENCE`  
**Rules:** `BTN-LOC-003`, `BTN-LOC-004`, `BTN-LOC-005`

### Syntax evidence

```text
visible = { has_variable = paris_commune_fra_perspective }
cooldown = { days = 90 }
# Separate vanilla fields also observed: possible, selected, effect.
```

### Use

Use visible for path-specific actions. Use possible for requirements that should leave a disabled action visible. Prefer native cooldowns for individual actions.

### Checks

- Inspect target button schema.
- Check disabled visibility and hover behavior.
- For a shared cooldown, keep the remaining time in the tooltip only.

### Limits

The fields come from the historical vanilla snapshot. Shared cooldown implementation and remaining-time display are not verified.

### Sources

- [1.9.0: `game/common/scripted_buttons/00_scripted_buttons.txt`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/common/scripted_buttons/00_scripted_buttons.txt#L1-L18) (blob `388ed7c86d6a6a0bbf280289a2ae177d3db64b20`)
- [1.9.0: `game/common/scripted_buttons/00_scripted_buttons.txt`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/common/scripted_buttons/00_scripted_buttons.txt#L42-L89) (blob `388ed7c86d6a6a0bbf280289a2ae177d3db64b20`)
