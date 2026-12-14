# Progress Bars patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-BAR-001: Native periodic progress factors

**Status:** `HISTORICAL_REFERENCE`  
**Rules:** `BAR-LOC-001`, `BAR-LOC-002`, `BAR-LOC-003`

### Syntax evidence

```text
monthly_progress = {
    add = {
        desc = "bonapartist_progress_from_characters"
        value = owner.var:bonapartist_progress_from_characters
    }
}
```

### Use

Define individual named factors. Keep the primary breakdown compact. Prefer the actual native periodic progress system rather than a separate GUI calculation.

### Checks

- Verify owner scope and calculation timing.
- Use the same factor source for the drift and explanation.
- Inspect the target progress-bar schema before copying this structure.

### Limits

Excerpt omits the enclosing conditional in the historical implementation. It is not a standalone copy-paste definition. Target source schema and inactive-factor presentation are not verified.

### Sources

- [1.9.0: `game/common/scripted_progress_bars/00_victoria_progress_bars.txt`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/common/scripted_progress_bars/00_victoria_progress_bars.txt#L9-L20) (blob `f46e01c6ef89dbd55e5cf9b0ab8f45161829d904`)
- [1.9.0: `game/common/scripted_progress_bars/scripted_progress_bars.md`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/common/scripted_progress_bars/scripted_progress_bars.md) (blob `bd7a37baf22bddbd6ca9e175ce6d1cafb9f7331a`)

## VP-BAR-002: Native periodic progress breakdown and binding

**Status:** `API_DOCUMENTED_WITH_HISTORICAL_EXAMPLE`  
**Rules:** `BAR-LOC-001`, `BAR-LOC-002`, `BAR-LOC-006`, `INF-LOC-002`

### Syntax evidence

```text
tooltip = "[ScriptedProgressBar.GetPeriodicProgressBreakdown]"
value = "[JournalEntry.GetCurrentBarProgress(ScriptedProgressBar.Self)]"
```

### Use

Reuse the engine-generated primary breakdown and native bar value. Use the correct JE and bar data context.

### Checks

- Verify the enclosing widget and blockoverride.
- Do not assume the float is in 0-100 units.
- Check target GUI context and exact rendered tooltip.

### Limits

The target dump confirms the getter names. The target GUI implementation was not retrieved. Secondary tooltips for individual factors are not established by this binding.

### Sources

- [1.9.0: `game/gui/journal_entry.gui`](https://github.com/tjysdsg/Victoria-3-files/blob/0e8b62590c36bc9fdd2c8cba3cb5dda255092656/game/gui/journal_entry.gui#L197-L201) (blob `e9442770dd1f3eac8164f2bdd2dc4792a3cb4758`)
- [1.15.3: `1.15.3/docs/data_types_uncategorized.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_uncategorized.txt#L48795) (blob `0e8cb62636aee5d97bb2bf1b747465744ecd3b15`)
- [1.15.3: `1.15.3/docs/data_types_uncategorized.txt`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/data_types_uncategorized.txt#L72243) (blob `0e8cb62636aee5d97bb2bf1b747465744ecd3b15`)
