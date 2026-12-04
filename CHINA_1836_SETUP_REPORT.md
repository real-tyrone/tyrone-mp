# China Rework Update I — 1836 setup implementation

> Kumul revision: the original eight-province / 15,200-person setup documented below is superseded by **55 contiguous provinces and 28,200 inhabitants**. See KUMUL_BOUNDARY_REVISION.md for the current province IDs, donor transfers and numbered map. Other country setup in this report remains unchanged.

## Final roster

| Class | Tag | Starting administration | Direct overlord |
|---|---|---|---|
| Viceroyalty | ZHI | Zhili Viceroyalty | CHI |
| Viceroyalty | AHU | Liangjiang Viceroyalty | CHI |
| Viceroyalty | HNA | Huguang Viceroyalty | CHI |
| Viceroyalty | YUE | Liangguang Viceroyalty | CHI |
| Viceroyalty | FRS | Min-Zhe Viceroyalty | CHI |
| Viceroyalty | XIB | Shaan-Gan Viceroyalty | CHI |
| Viceroyalty | YUN | Yun-Gui Viceroyalty | CHI |
| Viceroyalty | SIH | Sichuan Viceroyalty | CHI |
| Governorate | SHN | Shanxi Governorate | CHI |
| Governorate | SHA | Shandong Governorate | CHI |
| Frontier | MCH | Existing Manchurian Administration | CHI |
| Frontier | MGL | Existing Mongolian Administration | CHI |
| Frontier | XIN | Generalship of Ili | CHI |
| Frontier | XBI | Qinghai Administration | CHI |
| Frontier | IMG | Inner Mongolian Administration | CHI |
| Ordinary native vassal | TUV | Tannu Uriankhai | MGL |
| Ordinary native vassal | ALI | Altai Uriankhai | MGL |
| Ordinary native vassal | KML | Kumul Khanate | CHI |

Exactly 15 recognized imperial administration tags. Native minors are excluded from that tag set. No Henan, Guizhou or Taiwan country is created. Tibet, Korea and Lanfang setup is untouched.

## Territory and history

- Henan: AHU → ZHI. Retired the Henan negotiation buttons, events, triggers, monthly action, effects, script values and modifiers; removed associated integration gates and localized records.
- Qinghai: XIB → XBI.
- Hinggan and Alxa: MGL → IMG.
- Tuva: MGL → TUV.
- Altai: Qing-owned portion previously assigned to MGL → ALI; Russian holdings are untouched.
- Mongolia retains Urga and Uliastai.
- Kumul: a second state within STATE_DZUNGARIA, owned by KML, contains exactly xE00918, xDC641A, xA98C7C, xAF7B51, x60F478, xB3A81A, x354506, x40D207. The original Dzungarian province union is unchanged; no state region or province map changed.
- Other state history is unchanged. Existing building history and military formations are not redistributed. Aggregate recorded population and economic/military building levels are retained; detailed military redistribution remains a separate assignment.

## Population conservation

Moved the existing Khumul population block verbatim from region_state:CHI to region_state:KML in the installed 11_east_asia population history:

| Culture | Population | Religious handling |
|---|---:|---|
| Uighur | 12,000 | Original implicit assignment retained |
| Han | 200 | Original implicit assignment retained |
| Han | 500 | Explicit Sunni retained |
| Mongol | 1,000 + 1,000 | Both original entries retained |
| Kazakh (`kazak`) | 500 | Original implicit assignment retained |
| Total | 15,200 | No created or deleted inhabitants |

Whole-file and Dzungarian totals are conserved. No discrepancy with the approved source allocation was found.

## Identities, law fallbacks and administration

XBI: Tibetan/Mongol primary cultures, Gelugpa, Freedom of Conscience, Peasant Levies, Imperial Residency/Amban. IMG: Mongol, Gelugpa, Freedom of Conscience, Banner-League Administration/Jasak; civilian names Inner Mongolian Governorate and Inner Mongolia Province. TUV: Tuvan/Gelugpa, State Religion, Peasant Levies, Uriankhai Banner Administration/Amban-Noyon. ALI: Mongol/Animist, Freedom of Conscience, Peasant Levies, Uriankhai Banner Administration/Sula Amban. KML: Uighur/Sunni, State Religion, Religious Schools at institution level 1, Peasant Levies, Khanate/Khan/Prince, Bashir as ruler.

The installed laws do not contain the proposed Imperial Frontier Administration or Mongol Banner Levies variants. Existing regular parent laws are used: Monarchy and Peasant Levies. No new law variants or balance changes were introduced. IMG's active Army Model is explicitly retained during civilian conversion, so its traditions can remain intact as future variants become available.

XBI and IMG use existing frontier initialization (Loyalty 65, Autonomy 45, Corruption 30), 15% base remittance and the common tag/type recognition used by Governor's Accounts, governance, memorials, edicts, audits, warrants, development, integration and technology sharing. Their ordinary legislative access is gated behind civilian conversion; Manchuria's existing exception remains unchanged. Regional Compact II follows Inner Mongolia; Compact IV follows Qinghai.

The frontier subject type allows retaining subordinate subjects so Mongolia can hold its approved native vassals. Its own diplomatic plays, sways and public pact-creation actions remain disabled; no unrestricted acquisition action was added. Negotiated integration has no new subordinate-vassal restriction. Surviving TUV and ALI direct ordinary vassals are explicitly handed to the imperial court immediately before Mongolia's negotiated annexation. Native Altai treaty recognition/transfer was updated narrowly for the Chuguchak interaction. Existing Unified China rule/decision logic is preserved.

## Flag manifest

| Tag | Display name | Selected asset/source | COA | Texture path | Dependency |
|---|---|---|---|---|---|
| XBI | Qinghai Administration | GFM gfx/flags/XBI_monarchy.tga; explicitly approved by user | tyr_1836_xbi | gfx/coat_of_arms/textured_emblems/tyr_1836_xbi.dds | Historical refinement deferred by instruction |
| IMG | Inner Mongolian Administration | GFM gfx/flags/IMG_monarchy.tga | tyr_1836_img | gfx/coat_of_arms/textured_emblems/tyr_1836_img.dds | None; user authorized conversion/reuse |
| KML | Kumul Khanate | GFM gfx/flags/KML_monarchy.tga | tyr_1836_kml | gfx/coat_of_arms/textured_emblems/tyr_1836_kml.dds | None; user authorized conversion/reuse |
| ALI | Altai Uriankhai | Installed vanilla ALI flag | ALI | Native COA in game/common/coat_of_arms/coat_of_arms/02_countries.txt | None; existing native flag retained |
| TUV | Tannu Uriankhai | Existing vanilla default flag selection | DEFAULT | Native layered assets; no dedicated TUV texture found | Dedicated historical Tuva flag remains for manual selection; no invented or unrelated flag assigned |

External source root: C:/Program Files (x86)/Steam/steamapps/common/Victoria 2/mod/GFM. Converted TGA pixels to uncompressed BGRA DDS without changing design; explicit flag definitions use priority 5000. Unaffected countries' flag definitions are untouched.

## Validation and remaining testing

Targeted static validation checked script structure, exact Kumul province ownership and unchanged province union, unchanged state history outside Dzungaria, population totals and verbatim religious assignments, 15 administrative tags, native exclusions and vassal handover, referenced law/culture/religion definitions, and converted DDS headers. No game launch was performed.

In-game checklist:

1. Start a new 1836 split-Qing game. Confirm the 15 administrations and three native vassals, their capitals, direct overlords, cultures, faiths and governments.
2. Inspect the Dzungarian split: only eight Hami provinces belong to KML; confirm the engine places the split state's capital/hubs correctly. Check 15,200 Kumul inhabitants, Sunni Han and religious schooling.
3. Inspect IMG/XBI/KML flags and native ALI/TUV flag selection.
4. Open Governor's Accounts as XBI/IMG; verify 65/45/30, remittance, accounts and frontier technology sharing. Confirm native minors have no imperial accounts/directives.
5. Test regional compacts and civilian conversion; confirm IMG retains its army model and ordinary frontier directives remain gated until conversion.
6. Integrate Mongolia with both native vassals surviving: annexation succeeds and TUV/ALI become ordinary Qing vassals. Test Chuguchak with native Altai ownership.
7. Check the existing Unified China decision, Tibet/Korea/Lanfang, aggregate buildings and military formations, and new error.log entries.

## Modified files

- `common/coat_of_arms/coat_of_arms/tyr_china_1836.txt`
- `common/country_definitions/tyr_china_1836_frontiers.txt`
- `common/dynamic_country_names/tyr_china_1836.txt`
- `common/flag_definitions/tyr_china_1836.txt`
- `common/government_types/00_00_0_tyr_china_1836.txt`
- `common/government_types/00_00_chi_adm_government_types.txt`
- `common/history/characters/tyr_kumul_1836.txt`
- `common/history/global/zzzz_qing_administrations.txt`
- `common/history/pops/11_east_asia.txt`
- `common/history/states/00_states.txt`
- `common/journal_entries/chi_adm_governance.txt`
- `common/journal_entries/chi_adm_provincial_development_extension.txt`
- `common/on_actions/chi_adm_henan.txt`
- `common/script_values/chi_adm_henan.txt`
- `common/scripted_buttons/04_russia_buttons.txt`
- `common/scripted_buttons/chi_adm_henan.txt`
- `common/scripted_effects/chi_adm_henan.txt`
- `common/scripted_effects/chi_adm_negotiated_integration.txt`
- `common/scripted_effects/chi_adm_provincial_development_extension.txt`
- `common/scripted_guis/chi_adm_negotiated_integration.txt`
- `common/scripted_guis/chi_adm_provincial_development_extension.txt`
- `common/scripted_triggers/chi_adm_government_titles_eligibility.txt`
- `common/scripted_triggers/chi_adm_henan.txt`
- `common/scripted_triggers/chi_adm_negotiated_integration.txt`
- `common/scripted_triggers/chi_adm_provincial_development_extension.txt`
- `common/scripted_triggers/tyrone_qing_administrations.txt`
- `common/static_modifiers/chi_adm_henan.txt`
- `common/subject_types/tyrone_qing_administrations.txt`
- `common/scripted_triggers/chi_adm_core.txt`
- `events/chi_adm_henan_events.txt`
- `events/chi_qing_treaty_approval.txt`
- `gfx/coat_of_arms/textured_emblems/tyr_1836_img.dds`
- `gfx/coat_of_arms/textured_emblems/tyr_1836_kml.dds`
- `gfx/coat_of_arms/textured_emblems/tyr_1836_xbi.dds`
- `localization/english/chi_adm_l_english.yml`
- `localization/english/tyr_china_1836_l_english.yml`
