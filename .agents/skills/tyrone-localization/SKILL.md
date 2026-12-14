---
name: tyrone-localization
description: "Write or revise player-facing localization, tooltips, concepts, dynamic text, modifier names and GUI labels."
---

# tyrone-localization

Read `docs/guides/localization_style_guide.md` and the applicable sections of `tooltip_style_guide.md`; use `search_examples` for the relevant Golden Dataset category. Consult the decision register for revisions.
- Use historical-academic descriptions and varied immersive event flavor. Do not restate objectives or effects that native tooltips already show. Use exact vanilla terminology, natural concepts, dynamic scopes and grammatical fallback. No em dashes.
- Verify exact concept IDs, localization keys, icons, formatters and dynamic expressions with target vanilla/API. All custom mechanical values must derive from the same authoritative script values; do not hardcode a second copy.
- Keep primary progress-factor hover to name and contribution. Every non-obvious factor needs a secondary hover with current source, formula, coefficients, thresholds/caps if applicable and result. For shared cooldown, display remaining time only inside button hover and link the concept. Native JE modifiers stay separate.
- Verify narrative guarantees, conditional effects, units, signs and links; read the applicable approved example before finalizing. Use tyrone-validation after changes.
