# Gui patterns

Read `README.md` for evidence status. Read `unresolved_patterns.md` for open validation tasks.

## VP-GUI-001: Inject a modular journal-entry widget

**Status:** `HISTORICAL_REFERENCE`  
**Rules:** `INF-LOC-002`, `INF-LOC-003`, `VAN-LOC-005`

### Syntax evidence

```text
widget = {
    gui = "gui/journal_entry_widgets/ep2_japan_widgets.gui"
    name = "widget_je_meiji_restoration_daimyos_list"
    container = "custom_widget_container_3"
}
```

### Use

Prefer modular injection to replacing a full native JE panel. Confirm the widget name, GUI file, container anchor, and inherited data context.

### Checks

- Inspect the 1.15.3 journal_entry.gui and target JE.
- Verify an anchor exists and the widget is loaded.
- Do not copy an entire base game GUI to add a small component.

### Limits

Documented in the 1.13.0 digest with a vanilla excerpt. Exact anchors and schema have not been compared against the target installation.

### Sources

- [1.13.0: `1.13.0/major_features.md`](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.13.0/major_features.md#journal-gui-inject) (blob `897939d7663f4108a2605bf14e9ac3ab01af94e8`)
