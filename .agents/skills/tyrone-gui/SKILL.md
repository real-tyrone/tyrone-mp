---
name: tyrone-gui
description: "Implement or repair GUI widgets, data binding, custom journal interfaces, dynamic tooltips, icons and visual behavior."
---

# tyrone-gui

Read `docs/guides/gui_style_guide.md` and relevant JE/tooltip guidance. Inspect Latin American Patronage and exact target vanilla widgets. Retrieve `search_examples` patterns and `lookup_api` getters; verify asset paths with `lookup_asset`.
- Preserve working controls and use native widget/layout patterns. Separate gameplay state from local UI state. Do not hide a broken control as a fix. Keep GUI minimal: no extra descriptions/headings except explicit approval, native headings retained.
- Check selected scope, observer mode, empty/invalid data, scroll/clipping and disabled hover. Avoid expensive simulation calculation in rendering; do not presume getter frequency. Use the same values for presentation and execution.
- Trace widget callbacks and game effects, and audit player perspectives. Static wiring is not observed rendering. Use tyrone-validation; final performance review only as specified.
