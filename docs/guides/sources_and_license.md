# Sources and license

## Upstream attribution

These guides adapt design and documentation principles from [Victoria 3 Timeline Extended](https://github.com/jakeOmega/Vic3TimelineExtended), by jakeOmega and contributors. Upstream reference commit: `f37f305622ac5f3d9eb0a5e7ee874271f3f3ac55`.

| Local guide | Upstream source |
|---|---|
| Localization | [loc_style_guide.md](https://github.com/jakeOmega/Vic3TimelineExtended/blob/f37f305622ac5f3d9eb0a5e7ee874271f3f3ac55/docs/guides/loc_style_guide.md) |
| Tooltips | [tooltip_style_guide.md](https://github.com/jakeOmega/Vic3TimelineExtended/blob/f37f305622ac5f3d9eb0a5e7ee874271f3f3ac55/docs/guides/tooltip_style_guide.md) |
| GUI and journal entries | [gui_style_guide.md](https://github.com/jakeOmega/Vic3TimelineExtended/blob/f37f305622ac5f3d9eb0a5e7ee874271f3f3ac55/docs/guides/gui_style_guide.md) |
| Events | [event_creation_guide.md](https://github.com/jakeOmega/Vic3TimelineExtended/blob/f37f305622ac5f3d9eb0a5e7ee874271f3f3ac55/docs/guides/event_creation_guide.md) |
| Event guarantees | [event_text_guarantees.md](https://github.com/jakeOmega/Vic3TimelineExtended/blob/f37f305622ac5f3d9eb0a5e7ee874271f3f3ac55/docs/guides/event_text_guarantees.md) |
| Scripting | [scripting_best_practices.md](https://github.com/jakeOmega/Vic3TimelineExtended/blob/f37f305622ac5f3d9eb0a5e7ee874271f3f3ac55/docs/guides/scripting_best_practices.md) |

The guides are Tyrone-specific adaptations, revised after the owner interview. The drafting session inspected selected sections of the upstream guides, not all of their extensive technical reference material. No upstream tools, vanilla assets or parsed game data are included. Upstream rules specific to Timeline Extended are not automatically Tyrone policy.

## Owner decisions

Grill Me Q01-Q57, consolidated on 2026-12-14. See [decision register](decision_register.md). These decisions specify presentation requirements, not verified engine syntax.

## Tyrone MP sources

Reference commit: `e4ab23b3e81f6625b736f0a679036e295f38482b` in [real-tyrone/tyrone-mp](https://github.com/real-tyrone/tyrone-mp).

- [AGENTS.md](https://github.com/real-tyrone/tyrone-mp/blob/e4ab23b3e81f6625b736f0a679036e295f38482b/AGENTS.md)
- [.codex/conventions.md](https://github.com/real-tyrone/tyrone-mp/blob/e4ab23b3e81f6625b736f0a679036e295f38482b/.codex/conventions.md)
- [German journal entries](https://github.com/real-tyrone/tyrone-mp/blob/e4ab23b3e81f6625b736f0a679036e295f38482b/common/journal_entries/tyrone_germany.txt)
- [German progress bars](https://github.com/real-tyrone/tyrone-mp/blob/e4ab23b3e81f6625b736f0a679036e295f38482b/common/scripted_progress_bars/tyrone_germany_scripted_progress_bars.txt)
- [Latin American Patronage localization](https://github.com/real-tyrone/tyrone-mp/blob/e4ab23b3e81f6625b736f0a679036e295f38482b/localization/english/tyr_lap_compact_dashboard_l_english.yml)
- [Italian events](https://github.com/real-tyrone/tyrone-mp/blob/e4ab23b3e81f6625b736f0a679036e295f38482b/events/tyrone_italy.txt)

The game installation was not available. No game test, exact vanilla corpus comparison or full-repository lint audit was performed.

## Language reference

ASD-STE100: https://www.asd-ste100.org/STE_faq.html. This documentation uses selected controlled-language principles, not formal certification.

## Original upstream license

Source: https://github.com/jakeOmega/Vic3TimelineExtended/blob/main/LICENSE

MIT License

Copyright (c) 2024-2026 jakeOmega

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---

Scope. This license covers the work of this repository's authors: the mod's
script, interface and localization files, the Python tooling, the tests and
the documentation. It does not cover:

- Victoria 3 and its content, which belong to Paradox Interactive. Files that
  override, inject into or quote vanilla game files, and the parsed vanilla data
  under vanilla_parsed/, are included only so the mod can work with the game;
  Paradox's terms govern that material.
- Third-party material, such as images, logos and photographs under gfx/ whose
  source is not this repository's authors. Their own licenses apply.
