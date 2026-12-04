# Kuromi AI integration — Victoria 3 1.15.3

Sources: Kuromi's AI v8.0 (3227982912), PLG compatibility patch v1.0 (3845835607). Both archives declare 1.15.* support. Integrated into Tyrone; do not enable the two source workshop mods alongside this integration because their later replacements can undo these resolutions.

## Resolution policy

AI scoring only. Existing law effects, law variants, availability, autonomous investment rules, diplomatic permissions, military statistics, force sizing, and PLG maintenance remain authoritative. No new periodic on_actions or global iterators.

The installed default strategy was compared by field against vanilla and both archives. Its existing PLG foreign-state valuation short-circuit is retained verbatim. The compatibility patch's regional stance and strategic-interest wrappers are excluded; installed Tyrone regional scoring is retained. This also avoids importing the source default's minor-power regional restrictions. Diplomatic-play support retains Tyrone's existing definition.

## Individual conflict decisions

- default.subject_value: Kuromi AI
- default.wanted_construction_output: Kuromi AI
- default.max_active_stances: Kuromi AI
- default.building_group_weights: Kuromi AI
- default.subsidies: Kuromi AI
- default.goods_stances: Kuromi AI
- default.liberate_country_scores: Kuromi AI
- default.secret_goal_scores: Kuromi AI
- default.wargoal_scores: Kuromi AI
- default.strategic_region_stance_type_scores: retained Tyrone/PLG
- default.state_value: retained Tyrone/PLG
- default.strategic_region_scores: retained Tyrone/PLG
- default.diplomatic_play_support: retained Tyrone/PLG
- default.wanted_num_supply_ships: retained Tyrone/PLG
- law_internal_colonization: AI weight only; existing enactment rules and variants retained
- law_frontier_colonization: AI weight only; existing enactment rules and variants retained
- law_colonial_resettlement: AI weight only; existing enactment rules and variants retained
- law_colonial_exploitation: AI weight only; existing enactment rules and variants retained
- law_bakufu: AI weight only; existing enactment rules and variants retained
- law_agrarianism: AI weight only; existing enactment rules and variants retained
- law_religious_schools: AI weight only; existing enactment rules and variants retained
- law_private_schools: AI weight only; existing enactment rules and variants retained
- law_public_schools: AI weight only; existing enactment rules and variants retained
- law_presidential_republic: excluded Qing monarchy abolition weights
- law_parliamentary_republic: excluded Qing monarchy abolition weights
- law_council_republic: excluded Qing monarchy abolition weights
- law_corporate_state: excluded Qing monarchy abolition weights
- law_charitable_health_system: AI weight only; existing enactment rules and variants retained
- law_private_health_insurance: AI weight only; existing enactment rules and variants retained
- law_public_health_insurance: AI weight only; existing enactment rules and variants retained
- law_national_guard: AI weight only; existing enactment rules and variants retained
- law_third_section: AI weight only; existing enactment rules and variants retained
- law_okhrana: AI weight only; existing enactment rules and variants retained
- law_secret_police: AI weight only; existing enactment rules and variants retained
- law_guaranteed_liberties: AI weight only; existing enactment rules and variants retained
- law_extraordinary_commission: AI weight only; existing enactment rules and variants retained
- law_regulatory_bodies: AI weight only; existing enactment rules and variants retained
- law_worker_protections: AI weight only; existing enactment rules and variants retained
- law_commercialized_agriculture: AI weight only; existing enactment rules and variants retained
- law_peasant_proprietorship: AI weight only; existing enactment rules and variants retained
- law_local_police: AI weight only; existing enactment rules and variants retained
- law_dedicated_police: AI weight only; existing enactment rules and variants retained
- law_militarized_police: AI weight only; existing enactment rules and variants retained
- law_per_capita_based_taxation: AI weight only; existing enactment rules and variants retained
- law_proportional_taxation: AI weight only; existing enactment rules and variants retained
- law_poor_laws: AI weight only; existing enactment rules and variants retained
- law_wage_subsidies: AI weight only; existing enactment rules and variants retained
- law_old_age_pension: AI weight only; existing enactment rules and variants retained
- atmospheric_engine: Kuromi baseline research priority + Tyrone conditional priorities
- mechanical_tools: Kuromi baseline research priority + Tyrone conditional priorities
- steam_turbine: Kuromi baseline research priority + Tyrone conditional priorities
- radio: Kuromi baseline research priority + Tyrone conditional priorities
- telephone: Kuromi baseline research priority + Tyrone conditional priorities

Additional resolutions:

- National Guard and Secret Police: source weights already retain Tyrone's Hawaii +10000 priority; merged as AI weights only.
- Guaranteed Liberties: retain existing JE commitment priority, add institution affordability and source political rejection scoring; actual enactment rules unchanged.
- Proportional Taxation: retain Tyrone's existing reform-event +5000 branch, including forced-open-market support; add source tax-reform scoring without stacking the +5000 branch.
- University: source AI score retains the existing British-dictates branch. Only government AI scoring changes; university costs, research output and private investment fields remain untouched.
- Atmospheric Engine and Mechanical Tools: source baseline priority plus existing India railway and applicable rank/strategy bonuses. Steam Turbine, Radio and Telephone: source baseline priority; technology costs/effects unchanged.
- Knowledge Sharing: extract only each action's `ai` block. Actual permissions, treaties and effects remain installed Tyrone/vanilla definitions.
- Foreign Investment Rights: retain Tyrone's entire custom treaty AI and permissions rather than importing Kuromi's replacement.
- Trade Privilege: source AI block only; actual treaty permissions/effects unchanged.
- Military: exclude source army/navy script-value replacements, military modifier valuations, First Aid weighting, and changed supply-ship sizing. Installed Tyrone force sizing, mobilization and combat-unit composition remain intact.
- Autonomous investment: exclude shopkeeper-share modifier valuation, retain installed nationalization and investment-rights behavior; no investment_value or autonomous construction parameters imported.
- Qing monarchy abolition: exclude all four governance-law injections and remove all three Qing warlord-explosion strategy incentives, including the nationalist progressiveness floor of 100.
- Meiji: AI strategy and button AI chances only; existing buttons' conditions and effects remain intact.
- Election rigging event replacement: excluded to preserve existing Tyrone narrative/event mechanics; no events overwritten.

## Validation

Targeted static checks passed: braces, injection/replacement targets, all seven imported `kai_` helper definitions/references, typed law and institution references, and AI-only law/diplomacy injection surfaces. Compared protected default strategy fields against the pre-merge snapshot. Late-loading integration filenames ensure original law/building/technology definitions load before the scoring injections. No localization or workshop metadata is needed by the imported scoring code.

Game launch and AI simulation testing remain required. Static checks cannot establish runtime performance or behavior. Suggested smoke test: start a 1.15.3 game with Tyrone alone, inspect new errors after load and one monthly tick, and test Qing monarchy retention, AI economic strategies, native/custom law eligibility, player foreign construction, and existing military/PLG systems.

## Modified files

- `common/ai_strategies/zzzz_tyr_lag_ai_strategy.txt`
- `common/ai_strategies/zzzzzz_tyr_kuromi_kai_admin_strategies.txt`
- `common/ai_strategies/zzzzzz_tyr_kuromi_kai_diplomatic_strategies.txt`
- `common/ai_strategies/zzzzzz_tyr_kuromi_kai_political_strategies.txt`
- `common/scripted_triggers/zzzzzz_tyr_kuromi_helpers.txt`
- `common/script_values/zzzzzz_tyr_kuromi_helpers.txt`
- `common/defines/zzzzzz_tyr_kuromi_ai.txt`
- `common/laws/zzzzzz_tyr_kuromi_law_weights.txt`
- `common/buildings/zzzzzz_tyr_kuromi_government_scoring.txt`
- `common/technology/technologies/zzzzzz_tyr_kuromi_research.txt`
- `common/diplomatic_actions/zzzzzz_tyr_kuromi_knowledge_sharing.txt`
- `common/treaty_articles/zzzzzz_tyr_kuromi_trade_privilege.txt`
- `common/scripted_buttons/zzzzzz_tyr_kuromi_meiji.txt`
