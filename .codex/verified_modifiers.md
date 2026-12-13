# Verified modifier behavior in Victoria 3 1.15.3

These runtime results come from the mod owner's manual experiments. Codex checked the current scripts and installed definitions statically. Each result applies to the exact modifier keys tested.

| Keys tested | Owner-reported result | Definition pattern or context |
| --- | --- | --- |
| `country_enactment_success_chance_law_council_republic_add` | Functional | Country modifier patterned after vanilla's `country_enactment_success_chance_law_anarchy_add`, with `percent = yes`, `color = good`, `decimals = 0` and `game_data = { ai_value = 0 }`. A value of `0.05` adds five percentage points to Council Republic enactment success. |
| `goods_output_rubber_mult`, `goods_output_luxury_clothes_mult`, `goods_output_luxury_furniture_mult` | Functional | Multiplicative goods output with `percent = yes`, `color = good`, `decimals = 1` and `game_data = { ai_value = 0 }`, following the coffee definition. |
| `goods_output_coffee_mult`, `goods_output_grain_mult` | Functional | Existing Tyrone definitions in `tyrone_modifier_type_definitions.txt`. |
| `unit_combat_unit_type_line_infantry_morale_loss_mult` | Nonfunctional | Registered experimentally for line infantry. The exact test definition is unavailable. This result applies to the tested line infantry morale loss key. Other unit stats and unit types need their own runtime checks. |
| `building_group_bg_light_industry_employee_mult`, `building_group_bg_heavy_industry_employee_mult` | Functional | Existing definitions use `percent = yes`, `color = bad`, `decimals = 1` and `game_data = { ai_value = 0 }`. |
| `country_law_enactment_speed_mult` | Functional | Tested with Tyrone's existing `REPLACE:` definition and `script_only = yes`. |
| `country_brahmins_cultural_acceptance_mult` | Nonfunctional | The exact test definition is unavailable. Vanilla's separately defined `country_brahmins_acceptance_min_add` takes whole acceptance points, as shown in `00_caste_hegemony.txt`. |

## Law enactment migration

Victoria 3 1.13.9 replaced `country_law_enactment_time_mult` with `country_law_enactment_speed_mult`. Convert duration modifiers with `new_speed = 1 / (1 + old_time) - 1` and round to supported precision. For example, `-0.10` duration is approximately `+0.11111` speed, `-0.40` is approximately `+0.66667`, and `+0.20` is approximately `-0.16667`. Check for later intentional balance changes before revising existing speed values. [Victoria 3 Modding Digest 1.13.9](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/main/1.13.9/discord.md)

## Hotfix III static findings

- `country_authority_cost_add` is the native positive flat Authority expense in `common/modifier_type_definitions/00_modifier_types.txt`. Vanilla's `00_ep2_04_modifiers.txt` uses a value of 1 multiplied by the timed character-interaction cost. Tyrone now uses the same native expense for all eight interaction modifiers, preserving their existing magnitudes and lifetimes.
- Vanilla 1.15.3 registers `country_law_enactment_speed_mult` natively. The smoke-test log reports that Tyrone's `script_only` flag conflicts with this registration. Hotfix III inherits the native definition and preserves the existing effect values. The historical owner test above describes the previous definition.

## Mass Consumption and electricity: 1.15.3 static investigation

- The 1.15.3 engine modifier dump lists `goods_output_electricity_mult` as a registered dynamic `goods_output` modifier. The installed Niagara state trait uses it. Its application from a company prosperity modifier has not been measured in-game.
- The same dump lists `state_buy_orders_<good>_add` as potential dynamic state modifiers. The ammunition, artillery and small-arms variants are active and described as state buy orders. Tyrone explicitly registers its consumer-good variants and applies them to states. This supports the intended type and scope, but neither a listing nor registration proves that the consumer variants change market orders at runtime.
- Source: [1.15.3 engine modifier dump](https://raw.githubusercontent.com/Victoria-3-Modding-Co-op/Modding-Digests/main/1.15.3/docs/modifiers.log). Compare a save before and after each modifier in a market with no other changes before marking it functional.
