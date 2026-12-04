# Mandate, Fragile Unity and Sino-Japanese corrections

- Mixed Economic Policy no longer grants Mandate on law enactment. The Economic Direction JE completion awards +2 for mixed policy or +1 for Industry Banned once, using its existing completion marker and legacy per-reward flags. Existing saves that already received the old weekly reward do not receive it a second time.
- Taiping founding and the weekly existence check share `chi_mandate_taiping_penalty_applied`, so only one Mandate point is deducted. The founding event has its own one-time Fragile Unity penalty guard. The later Taiping truce/interruption penalty remains independent.
- Mandate completion's permanent consolidation and one-time +1 Fragile Unity are unchanged. Self-Strengthening +2 and Taiping victory +1 retain their existing one-time guards. Early Army Modernization and Confucian Scholars completion now have explicit one-time Mandate reward guards. The unreferenced hidden `chi_mandate.3` also has a one-time guard.
- The Security Restoration centralization reward remains a separate +1 following an uprising's -2 Mandate penalty; it is a per-conflict recovery, not a provincial annexation reward. No annexation reward was added.
- Japanese humiliation continues to record Russia–Japan results but no longer deducts Fragile Unity. Japanese victory applies one guarded -1 Fragile Unity when that JE is active. The forced Warlord defeat flag and outcome condition were removed; ordinary failure at zero remains. Existing Chinese-victory override, victory requirements, countdown, humiliation conditions, reward selection and 20-year China modifier remain unchanged.
- Existing saved countries that completed Early Army Modernization or Confucian Scholars before the new guard variables existed have no automatic backfill of those two new flags. Their completed JEs normally cannot award again; if another mod or console forcibly reopens them, the first reopened completion can award once. No reward history was fabricated for old saves.

Validation: targeted static checks passed for balanced scripts, shared Taiping guard, guarded economic rewards, preserved humiliation tracking, one-time Japanese victory penalty, and the 20-year modifier. In-game testing, including a Taiping outbreak and a Sino-Japanese victory in an existing save, remains necessary.

Modified files:
- `common/laws/00_economic_system.txt`
- `common/journal_entries/tyrone_china.txt`
- `events/heavenly_kingdom_events.txt`
- `common/war_goal_types/08_humiliation.txt`
- `common/scripted_effects/tyr_sino_japanese.txt`
- `common/journal_entries/00_warlord_china.txt`
- `events/chi_mandate_events.txt`
- `localization\english\tyr_sino_japanese_l_english.yml`
