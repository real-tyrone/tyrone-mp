# Kumul boundary and population revision

Primary reference: supplied Victoria 2 map, cross-checked against installed HFM province 1599 (Kumul), RGB 32/144/128. Secondary reference: supplied modern Hami prefecture map. The Victoria 2 province shape was aligned locally to Victoria 3 using Urumqi, Urga and Lanzhou references, then corrected to the existing Xinjiang/Mongolia border. Existing Victoria 3 provinces were selected by majority overlap and visual inspection. This is an approximation between different map projections and province scales, not an exact geographic overlay.

The current outline has **55 contiguous provinces**, retaining the previous 32 and adding 23 from the Dzungarian part of the Generalship of Ili. Every selected province is in STATE_DZUNGARIA. No neighboring state region, province boundaries, flag, government, ruler, capital assignment or subject relationship changed.

## Current border correction

The previous 32-province approximation left Ili-controlled strips toward the outer boundaries. This correction adds 23 provinces and assigns Kumul the easternmost Dzungarian territory up to Gansu and Mongolia. The western edge remains an approximation of the Hami/Victoria 2 outline using whole provinces. No state-region or map geometry changed.

**Added IDs:**

```paradox
x1433E4 x209080 x215B65 x26D431 x374810 x3BE0B5 x4A4C3F x530C6B x5386D4 x7F3EDD x8F1E87 xA603F2 xAD8B97 xB35201 xB7A8F3 xB9D609 xBF3160 xD1D99D xE2FB57 xE4C3B1 xEB9468 xF5A2D0 xFFCF37
```

**Verified ownership:** KML owns all 55 listed provinces; CHI owns the remaining Dzungarian history provinces, subsequently transferred to XIN by the existing startup script. No selected province remains assigned to CHI/XIN. Kumul directly borders 14 province pairs with Gansu and 20 with Uliastai (Mongolia). Exact contact pairs are recorded in the JSON manifest. All 55 selected provinces form one edge-connected component.

## Revised province IDs

Numbers match the current preview map.

| Number | Province ID | Change in this correction |
|---|---|---|
| 1 | `x07F0AF` | Retained |
| 2 | `x0C88B1` | Retained |
| 3 | `x12ACAE` | Retained |
| 4 | `x1433E4` | Added from Ili |
| 5 | `x1B0B79` | Retained |
| 6 | `x1D5C5B` | Retained |
| 7 | `x209080` | Added from Ili |
| 8 | `x215B65` | Added from Ili |
| 9 | `x26D431` | Added from Ili |
| 10 | `x311E86` | Retained |
| 11 | `x33E4BE` | Retained |
| 12 | `x354506` | Retained |
| 13 | `x373176` | Retained |
| 14 | `x374810` | Added from Ili |
| 15 | `x3BE0B5` | Added from Ili |
| 16 | `x40D207` | Retained |
| 17 | `x445580` | Retained |
| 18 | `x4A4C3F` | Added from Ili |
| 19 | `x530B3A` | Retained |
| 20 | `x530C6B` | Added from Ili |
| 21 | `x5386D4` | Added from Ili |
| 22 | `x560AAC` | Retained |
| 23 | `x5B2A4A` | Retained |
| 24 | `x60F478` | Retained |
| 25 | `x7F3EDD` | Added from Ili |
| 26 | `x88F2AD` | Retained |
| 27 | `x8F1E87` | Added from Ili |
| 28 | `x9E9BA1` | Retained |
| 29 | `xA0EE7C` | Retained |
| 30 | `xA603F2` | Added from Ili |
| 31 | `xA64035` | Retained |
| 32 | `xA98C7C` | Retained |
| 33 | `xAD8B97` | Added from Ili |
| 34 | `xAF7B51` | Retained |
| 35 | `xB35201` | Added from Ili |
| 36 | `xB3A81A` | Retained |
| 37 | `xB4E043` | Retained |
| 38 | `xB7A8F3` | Added from Ili |
| 39 | `xB9D609` | Added from Ili |
| 40 | `xBF3160` | Added from Ili |
| 41 | `xC566EF` | Retained |
| 42 | `xC74F92` | Retained |
| 43 | `xCF5453` | Retained |
| 44 | `xD1D99D` | Added from Ili |
| 45 | `xDC641A` | Retained |
| 46 | `xE00918` | Retained |
| 47 | `xE2FB57` | Added from Ili |
| 48 | `xE3D9DC` | Retained |
| 49 | `xE4C3B1` | Added from Ili |
| 50 | `xEB9468` | Added from Ili |
| 51 | `xF362CE` | Retained |
| 52 | `xF5A2D0` | Added from Ili |
| 53 | `xFD7F94` | Retained |
| 54 | `xFDBF2F` | Retained |
| 55 | `xFFCF37` | Added from Ili |

## Population transfers

| Source/recipient | Before | After | Change |
|---|---:|---:|---:|
| Dzungaria/CHI history: northern Uighur entry (subsequently Ili) | 4,000 | 1,000 | -3,000 |
| Dzungaria/CHI history: Turfan Uighur entry (subsequently Ili) | 10,000 | 0 | -10,000 |
| Kumul Uighur entry | 12,000 | 25,000 | +13,000 |
| Kumul Mongol entries | 2,000 | 2,000 | 0 |
| Kumul Han entries | 700 | 700 | 0 |
| Kumul Kazakh entry | 500 | 500 | 0 |
| **Kumul total** | **15,200** | **28,200** | **+13,000** |

The fully transferred Turfan create_pop entry is removed rather than leaving a zero-size pop. Both donor entries are already within Dzungaria; no Tianshan or other population history is changed. Existing Uighur religious handling is retained, and the explicit 500-person Sunni Han entry remains unchanged.

## Validation

Static checks passed for edge-connectedness of all 55 selected provinces, conservation of the original province ownership union, unchanged state and pop history outside Dzungaria, total population conservation, 28,200 Kumul inhabitants and retained explicit Sunni Han. Flag/government/ruler/subject files were not modified. In-game new-start confirmation is still needed; existing saves will retain their stored borders and population.

## Modified files

- common/history/states/00_states.txt
- common/history/pops/11_east_asia.txt
- KUMUL_BOUNDARY_REVISION.md / .json / .png
- China setup report/checklist updated to refer to this revision.

For this border correction, the entire population history file is byte-identical to the prior 28,200 setup. Only Dzungarian state ownership and verification artifacts changed.
