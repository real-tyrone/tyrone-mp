# Qing ordinary-vassal restrictions

Qing requires Nationalism before using standard annexation against its directly held Tibet, Tannu Uriankhai, Altai Uriankhai or Kumul. Mongolian direct ordinary-vassal annexation of TUV/ALI requires Qing's Nationalism. Korea and Lanfang require Qing's Nationalism for ordinary autonomy reduction, both diplomatic action and diplomatic play. The ordinary annex war goal also checks the named-subject requirement to prevent alternate demand paths from bypassing it. The existing custom administrative-subject exclusion remains in place.

Negotiated Mongolia integration transfers every direct ordinary vassal to the imperial court before annexation, using ordinary vassal pacts. The custom forced-integration war goal calls the same handover on enforcement. Standard infamy, liberty-desire, play/wargoal conditions and unrelated subjects are not changed. No Central Archives, Mandate or territorial adjacency condition was added to ordinary vassals.

## Future AI work

AI Qing should actively pursue annexation of eligible ordinary vassals after researching Nationalism, but only when the target directly borders Qing-owned territory. This adjacency requirement must not apply to human players. No new AI behavior is implemented here.

## Validation and engine-sensitive limitations

Targeted static checks passed for balanced script, named/direct subject scope, Nationalism gates, retained administrative protection and both handover call sites. In-game verification remains necessary for two engine-sensitive behaviors:

1. Frontier administrations use `can_start_own_diplomatic_plays = no`. Mongolia receives a narrow exception to the scripted `aggressive_diplomatic_plays_permitted` condition, but it is not yet verified whether the engine also enforces the subject-type restriction independently. That independent gate may prevent the standard play from opening. The subject type was not globally relaxed because that would let every frontier administration initiate unrelated plays.
2. The forced-integration war goal calls the handover in `on_enforced`, whose ordering relative to the engine's built-in annexation has not been verified. If the target is destroyed first, an earlier supported hook is needed. Negotiated integration transfers the vassals before the scripted annexation.

Test: pre/post-Nationalism actions for CHI and MGL; ordinary requirements and infamy; KOR/LAN autonomy; standard annexation remains blocked against all Qing administrations; negotiated and forced integration of MGL with surviving TUV/ALI; human targets without adjacency. No new AI logic was introduced.

## Modified files
- `common/scripted_triggers/tyrone_qing_administrations.txt`
- `common/diplomatic_plays/tyrone_qing_subject_play_restrictions.txt`
- `common/diplomatic_actions/tyrone_decrease_autonomy.txt`
- `common/war_goal_types/00_annex_country.txt`
- `common/scripted_effects/chi_adm_negotiated_integration.txt`
- `common/war_goal_types/chi_adm_negotiated_integration.txt`
- `localization\english\tyr_qing_vassal_restrictions_l_english.yml`
