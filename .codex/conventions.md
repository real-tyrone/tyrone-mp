# Regole condivise della mod

## Struttura dei file

- In ogni categoria di `common` e in `events`, usare un file `.txt` per ogni nazione o voce principale (major entry).
- La regola comprende, per esempio, `journal_entries`, `static_modifiers`, `scripted_triggers` e `scripted_effects`.
- Le eccezioni saranno definite progressivamente, esaminando i file uno alla volta. Non introdurre eccezioni automaticamente.

## Naming dei file

- Per i file sopra indicati, usare `tyrone_<nome_nazione>.txt` oppure `tyrone_<nome_entry>.txt`.
- Esempi: `tyrone_scandinavia.txt`, `tyrone_italy.txt`.
- Anche le eccezioni al naming saranno definite progressivamente, file per file.

## Ambito

- Questa cartella raccogliera le skill condivise, le regole di lint e le altre convenzioni della mod.
- Per ora sono definite soltanto le regole di naming e struttura riportate sopra.

## Eccezione: amendments

- In `common/amendments` mantenere due file: `vanilla_amendments.txt` per le definizioni vanilla sovrascritte con `REPLACE:`, e `tyrone_amendments.txt` per gli amendments aggiunti dalla mod.

## Eccezione: buildings

- In `common/buildings` mantenere `vanilla_buildings.txt` per gli override e le iniezioni sugli edifici vanilla, e `tyrone_buildings.txt` per gli edifici aggiunti dalla mod e le relative iniezioni. Conservare l'ordine delle operazioni sulla stessa chiave.

## Eccezione: character_interactions

- In `common/character_interactions` mantenere `vanilla_character_interactions.txt` per gli override e le iniezioni sugli interazioni vanilla, e `tyrone_character_interactions.txt` per gli interazioni aggiunte dalla mod e le relative iniezioni. Conservare l'ordine delle operazioni sulla stessa chiave.

## Eccezione: character_templates

- In `common/character_templates` mantenere `vanilla_character_templates.txt` per gli override vanilla e `tyrone_character_templates.txt` per i template custom.

## Eccezione: combat_unit_types

- In `common/combat_unit_types` mantenere tre file: `vanilla_combat_unit_types.txt` per gli override vanilla, `tyrone_combat_unit_types.txt` per le unita custom Tyrone e `tyrone_gasgunsandgrubs_combat_unit_types.txt` per i contenuti GasGuns&Grubs. Conservare contenuti e ordine delle operazioni.

## Eccezione: commander_ranks

- In `common/commander_ranks` mantenere `vanilla_commander_ranks.txt` per gli override e le iniezioni sui gradi vanilla, e `tyrone_commander_ranks.txt` per i gradi aggiunti dalla mod e le relative iniezioni. Conservare l'ordine delle operazioni sulla stessa chiave.

## Eccezione: company_types

- In `common/company_types` usare `vanilla_companies_<regione>.txt` per gli override vanilla con `REPLACE:` e `tyrone_companies_<regione>.txt` per le compagnie custom. Usare `generic` per le compagnie senza una regione specifica. I contenuti dei DLC sono ripartiti geograficamente. Preservare chiavi, contenuti e ordine delle operazioni sulla stessa chiave; verificare duplicati e riferimenti dopo ogni riorganizzazione.

## Eccezione: country_creation

- In `common/country_creation` usare `vanilla_country_creation_<regione>.txt` per gli override vanilla con `REPLACE:` e `tyrone_country_creation_<regione>.txt` per le definizioni custom. Il database supporta i Database Entry Modes; le nuove chiavi non richiedono un prefisso. Preservare chiavi e contenuti.

## Eccezione: country_definitions

- In `common/country_definitions` usare `vanilla_country_definitions_<regione>.txt` per gli override vanilla con `REPLACE:` e `tyrone_country_definitions_<regione>.txt` per i tag custom. Il database supporta i Database Entry Modes, come documentato nel Dev Diary ufficiale #164. Verificare sempre le chiavi rispetto al vanilla: anche un file di contenuti custom puo contenere tag vanilla. Preservare tag e proprieta.

## Eccezione: country_formation

- In `common/country_formation` mantenere due file nella cartella principale: `vanilla_country_formation.txt` per gli override vanilla con `REPLACE:` e `tyrone_country_formation.txt` per le formazioni custom. Il database supporta i Database Entry Modes (Dev Diary ufficiale #164). Preservare tag, condizioni e conseguenze delle formazioni; verificare chiavi duplicate e contenuti.

## Eccezione: customizable_localization

- In `common/customizable_localization` usare `vanilla_customizable_localization.txt` per gli override vanilla e `tyrone_<nazione>_customizable_localization.txt` per i contenuti custom nazionali. Per i sistemi sovranazionali o condivisi usare il nome della major entry, oppure `shared`. Preservare chiavi, direttive e ordine dei blocchi `text`; rimuovere duplicati solo se equivalenti.

## Eccezione: decisions

- In `common/decisions` usare `vanilla_decisions.txt` per gli override vanilla e `tyrone_<nazione>_decisions.txt` per i contenuti nazionali custom e `entry_tyrone_<major_entry>_decisions.txt` per le major entry e i sistemi condivisi. Preservare chiavi, condizioni, effetti e ordine delle direttive sulla stessa chiave. Il doppio `REPLACE:british_raj_decision` e intenzionale: la definizione finale disabilita la decisione legacy. Rimuovere duplicati soltanto quando identici.

## Eccezione: decrees

- In `common/decrees` raccogliere tutti i decreti in `tyrone_decrees.txt`, con `REPLACE:` sulle definizioni vanilla. Preservare contenuti e ordine.

## Eccezione: defines

- In `common/defines` raccogliere tutte le definizioni in `tyrone_defines.txt`, con un blocco per namespace. Preservare valori, espressioni e ordine delle assegnazioni; non applicare i prefissi dei Database Entry Modes ai defines.

## Eccezione: diplomatic_actions

- In `common/diplomatic_actions` usare `vanilla_diplomatic_actions.txt` per gli override e le iniezioni vanilla, `tyrone_<nazione>_diplomatic_actions.txt` per i contenuti nazionali custom e `tyrone_general_diplomatic_actions.txt` per quelli trasversali. Accorpare tutte le azioni cinesi custom nel file China. Preservare chiavi, condizioni, effetti e ordine delle direttive sulla stessa chiave, incluso il doppio override di `da_decrease_autonomy`.

## Eccezione: diplomatic_plays

- In `common/diplomatic_plays` usare `vanilla_diplomatic_plays.txt` per gli override vanilla con `REPLACE:`, `tyrone_<nazione_o_area>_diplomatic_plays.txt` per i contenuti nazionali custom e `tyrone_general_diplomatic_plays.txt` per quelli trasversali. Accorpare i plays cinesi custom nel file China. Preservare chiavi, war goal, condizioni ed effetti; verificare duplicati e riferimenti ai war goal.

## Eccezione: dynamic_country_names

- In `common/dynamic_country_names` mantenere soltanto `vanilla_dynamic_country_names.txt` e `tyrone_dynamic_country_names.txt`, classificando per presenza della chiave nel database vanilla dei nomi dinamici. Preservare ordine, priorita, condizioni e chiavi di localizzazione. Usare le varianti `*_OR_CREATE` quando il target non e ancora definito; eliminare solo duplicati identici.

## Eccezione: flag_definitions

- In `common/flag_definitions` mantenere soltanto `vanilla_flag_definitions.txt` e `tyrone_flag_definitions.txt`, classificando per presenza della chiave nel database vanilla delle bandiere. Il supporto dei Database Entry Modes e confermato dal Dev Diary ufficiale #164. Preservare ordine delle direttive, priorita, trigger, riferimenti ai CoA e variabili `@` con le loro dipendenze; rimuovere soltanto duplicati identici.

## Eccezione: game_concepts

- In `common/game_concepts` raccogliere tutti i concetti in `tyrone_concepts.txt`. Preservare chiavi, contenuti e ordine; verificare duplicati e sovrapposizioni con il vanilla.

## Eccezione: game_rules

- In `common/game_rules` raccogliere tutte le regole in `tyrone_gamerules.txt`. Preservare chiavi, contenuti e ordine; verificare duplicati e sovrapposizioni con il vanilla.

## Eccezione: government_types

- In `common/government_types` raccogliere tutti i governi in `tyrone_government_types.txt`. Preservare ordine di selezione, condizioni, titoli e callback; mantenere esplicite le direttive sugli override vanilla.

## Eccezione: journal_entry_groups

- In `common/journal_entry_groups` mantenere soltanto `vanilla_journal_entry_groups.txt` per gli override vanilla e `tyrone_journal_entry_groups.txt` per i gruppi custom. Preservare chiavi, ordine e contesto esplicito `country`/`none`; non cambiare il contesto durante il riordino.

## Eccezione: ideologies

- In `common/ideologies` mantenere soltanto `vanilla_ideologies.txt` per gli override e le iniezioni sulle chiavi del database vanilla e `tyrone_ideologies.txt` per quelle custom. Preservare posizioni sulle leggi, condizioni e ordine delle direttive, incluso il doppio override di `ideology_vanguardist`. Usare `*_OR_CREATE` se il target non e definito.

## Eccezione: messages

- In `common/messages` mantenere soltanto `vanilla_messages.txt` per gli override delle chiavi vanilla e `tyrone_messages.txt` per i messaggi custom. Preservare chiavi, gruppi, tipo di notifica, suoni, contenuti e direttive esistenti.

## Eccezione: modifier_type_definitions

- In `common/modifier_type_definitions` mantenere soltanto `vanilla_modifier_type_definitions.txt` e `tyrone_modifier_type_definitions.txt`, classificando per presenza della chiave nel database vanilla dei tipi di modificatore. Preservare ordine, proprieta dei modificatori e contenuti. Usare le varianti `*_OR_CREATE` quando il target non e ancora definito; eliminare solo duplicati identici.

## Eccezione: named_colors

- In `common/named_colors` mantenere soltanto `vanilla_named_colors.txt` per le chiavi vanilla e `tyrone_named_colors.txt` per quelle custom, ciascuno con un blocco `colors`. Preservare spazi colore RGB/HSV, valori e ordine delle sovrascritture; eliminare solo duplicati identici. Non applicare prefissi da database alle singole dichiarazioni dei colori.

## Eccezione: on_actions

- In `common/on_actions` usare `vanilla_on_actions.txt` per gli hook e le pool gia presenti nel vanilla, `tyrone_<nazione>_on_actions.txt` per gli handler nazionali custom e `00_tyrone_on_actions.txt` per quelli generici. Centralizzare tutte le aggiunte alla stessa chiave per preservarne la sequenza. Non applicare automaticamente `REPLACE:`/`INJECT:`: on_actions usa regole di accodamento specifiche; piu trigger/effect sulla stessa chiave richiedono una verifica dedicata.
- Eccezione necessaria: mantenere `00_on_actions_yearly.txt` con solo un commento, per mascherare il file vanilla originale ed evitare il caricamento aggiuntivo delle sue pool. Il codice accorpato si trova in `vanilla_on_actions.txt`.

## Eccezione: political_movements

- In `common/political_movements` mantenere soltanto `vanilla_political_movements.txt` per gli override e le iniezioni sulle chiavi del database vanilla e `tyrone_political_movements.txt` per quelle custom. Preservare ideologie associate, condizioni di creazione e scioglimento e ordine delle direttive, inclusi gli override successivi di `movement_fascist` e `movement_pro_slavery`. Usare `*_OR_CREATE` se il target non e definito.

## Eccezione: categorie power bloc

- In `power_bloc_coa_pieces`, `power_bloc_identities`, `power_bloc_map_textures`, `power_bloc_principle_groups` e `power_bloc_principles` usare un solo file `tyrone_<categoria>.txt` per cartella. Applicare `REPLACE:` alle chiavi gia presenti nel rispettivo database vanilla; lasciare senza prefisso le nuove definizioni. Preservare contenuti e ordine e verificare che la rinomina non ripristini voci vanilla precedentemente escluse dal file originale.

## Eccezione: production_method_groups

- In `common/production_method_groups` mantenere soltanto `vanilla_production_method_groups.txt` per gli override vanilla e `tyrone_production_method_groups.txt` per le definizioni custom. Usare `REPLACE:` per le sostituzioni integrali vanilla, preservare gli `INJECT:` mirati e le direttive `*_OR_CREATE` delle chiavi custom quando gia presenti. Prima di rinominare vecchi override di file interi, verificare che non vengano ripristinate voci vanilla precedentemente escluse. Preservare contenuti e ordine dei metodi produttivi.

## Eccezione: production_methods

- In `common/production_methods` mantenere soltanto `vanilla_production_methods.txt` per gli override vanilla e `tyrone_production_methods.txt` per le definizioni custom. Usare `REPLACE:` per le sostituzioni integrali vanilla, preservare gli `INJECT:` mirati e le direttive `*_OR_CREATE` delle chiavi custom quando gia presenti. Prima di rinominare vecchi override di file interi, verificare che non vengano ripristinate voci vanilla precedentemente escluse. Preservare contenuti e ordine delle definizioni.

## Eccezione: script_values

- In `common/script_values` usare `vanilla_script_values.txt` per gli override vanilla con direttive esplicite, `tyrone_<nazione>_script_values.txt` per i valori nazionali custom e `00_tyrone_script_values.txt` per quelli generici o condivisi. Preservare formule, costanti, chiavi e ordine. La rinomina del vecchio file infamy rende disponibili i due helper vanilla `state_infamy_gdp_share_uncapped` e `state_infamy_population_share_uncapped`, non richiamati dalle formule mod mantenute.

## Eccezione: scripted_buttons

- In `common/scripted_buttons` usare `00_vanilla_scripted_buttons.txt` per gli override vanilla, `tyrone_<nazione>_scripted_buttons.txt` per i pulsanti nazionali custom e `00_tyrone_scripted_buttons.txt` per quelli generici. Preservare chiavi, visibilita, condizioni, effetti e ordine delle direttive sulla stessa chiave. Eliminare soltanto duplicati identici e verificare eventuali pulsanti vanilla esclusi dai vecchi override di file interi.

## Eccezione: scripted_effects

- In `common/scripted_effects` usare `00_vanilla_scripted_effects.txt` per gli override vanilla con `REPLACE:`, `tyrone_<nazione>_scripted_effects.txt` per gli effetti nazionali custom e `00_tyrone_scripted_effects.txt` per quelli generici o condivisi. Non usare `INJECT:` per aggiungere istruzioni a scripted effects: la sostituzione del corpo deve essere integrale. Preservare nomi, parametri, scope, corpi degli effetti e ordine; verificare duplicati e voci vanilla prima escluse.

## Eccezione: scripted_guis

- In `common/scripted_guis` usare `00_vanilla_scripted_guis.txt` per gli override vanilla con `REPLACE:`, `tyrone_<nazione>_scripted_guis.txt` o `tyrone_<meccanica>_scripted_guis.txt` per il contenuto custom e `00_tyrone_scripted_guis.txt` per eventuali GUI generiche non assegnabili. Preservare chiavi, scope, condizioni ed effetti; eliminare solo duplicati identici e verificare le voci vanilla escluse dai vecchi file.

## Eccezione: scripted_progress_bars

- In `common/scripted_progress_bars` usare `00_vanilla_scripted_progress_bars.txt` per gli override vanilla, `tyrone_<nazione>_scripted_progress_bars.txt` o `tyrone_<major_entry>_scripted_progress_bars.txt` per il contenuto custom e `00_tyrone_scripted_progress_bars.txt` per eventuali barre generiche. Il suffisso e quello della categoria, non `script_values`. Preservare corpi e ordine delle definizioni multiple; mantenere le direttive esistenti e usare `REPLACE:` sulle sostituzioni integrali vanilla prive di prefisso. Le sequenze differenti di `company_equity_progress_bar` e `fascism_progress_bar` sono conservate. Nessuna voce vanilla prima esclusa viene ripristinata.

## Eccezione: scripted_triggers

- In `common/scripted_triggers` usare `00_vanilla_scripted_triggers.txt` per gli override vanilla con `REPLACE:` o direttive gia esplicite; `tyrone_<nazione>_scripted_triggers.txt`, `tyrone_<major_entry>_scripted_triggers.txt` o `tyrone_<meccanica>_scripted_triggers.txt` per il contenuto custom; `00_tyrone_scripted_triggers.txt` per i trigger generici. Non usare il suffisso `script_values`. Non usare `INJECT:` per accodare condizioni: per i scripted triggers sostituisce il corpo. Preservare chiavi, parametri, scope, corpi e ordine delle definizioni multiple, comprese le due versioni di `country_can_form_power_bloc` e di `country_is_valid_qing_treaty_partner`. Nessuna voce vanilla prima esclusa ripristinata. Nella riorganizzazione e stata rimossa una parentesi di chiusura isolata preesistente dopo `tyr_ssm_navy_ready` nel vecchio `tyrone_self_strengthening.txt`, senza modificare i corpi dei trigger.

## Eccezione: state_traits

- In `common/state_traits` usare `vanilla_<regione>.txt` per le definizioni presenti nel database vanilla, ripartite secondo la regione del file vanilla installato, con `REPLACE:` per le sostituzioni integrali prive di direttiva. Raccogliere tutti i tratti custom nel file esistente `00_tyrone_state_traits.txt`. Preservare chiavi, corpi, modificatori e ordine delle operazioni; eliminare solo duplicati identici. Verificare le voci vanilla prima escluse dai vecchi file.
- Il 7 dicembre 2026 l utente ha autorizzato esplicitamente il ripristino di `state_trait_american_copper_belt`, `state_trait_copper_country`, `state_trait_domeyko_fault` e `state_trait_african_copper_belt` tramite la rinomina dei vecchi file: vengono caricati direttamente dal vanilla, senza copiarli nella mod. Non considerarli una regressione. `state_trait_malaria` e `state_trait_severe_malaria` sono override vanilla in `vanilla_generic.txt`; `state_trait_vistula_river` e custom rispetto al vanilla installato e appartiene a `00_tyrone_state_traits.txt`.

## Eccezione: events custom Tyrone

- Accorpare soltanto gli eventi custom in `events/tyrone_<nazione>.txt`, `events/tyrone_<major_entry>.txt` o `events/00_tyrone_generic.txt`. Classificare tramite gli ID nel vanilla installato, non tramite il nome del file o del namespace. Preservare ID, namespace, corpi, scope, trigger, opzioni e riferimenti di localizzazione. Non applicare direttive da database agli eventi.
- I file di soli override vanilla restano invariati. Nei file misti estrarre soltanto i blocchi custom, conservando il percorso originale, tutte le dichiarazioni namespace e i blocchi vanilla invariati; non riorganizzare ancora il vanilla. I file misti conservati sono `congo_free_state_events.txt`, `egyptian_crisis_events.txt`, `heavenly_kingdom_events.txt`, `manifest_destiny_events.txt`, `balkans_events/eastern_question.txt` e `iberia_events/portuguese_colonialism_events.txt`. Nessun evento vanilla prima mascherato viene ripristinato.

## Eccezione: treaty_articles

- In `common/treaty_articles` mantenere `vanilla_treaty_articles.txt` per gli override delle chiavi presenti nel database vanilla installato e `tyrone_treaty_articles.txt` per gli articoli custom. La categoria supporta i Database Entry Modes (elenco modding 1.12.0: `common/treaty_articles`); applicare `REPLACE:` alle sostituzioni integrali vanilla prive di direttiva, preservando gli `INJECT:` mirati e le direttive `*_OR_CREATE` esistenti. Non usare una direttiva `CREATE:` autonoma. Preservare chiavi, corpi, scope, condizioni, effetti, valori e ordine delle operazioni sulla stessa chiave. Non eliminare iniezioni ripetute presumendo che siano duplicati innocui. Verificare che le rinomine non ripristinino articoli vanilla prima esclusi.

## Eccezione: war_goal_types

- In `common/war_goal_types` mantenere `vanilla_war_goal_types.txt` per gli override delle chiavi presenti nel database vanilla installato e `tyrone_war_goal_types.txt` per gli obiettivi di guerra custom. La categoria supporta i Database Entry Modes (elenco modding 1.12.0: `common/war_goal_types`); applicare `REPLACE:` alle sostituzioni integrali vanilla prive di direttiva, preservando gli `INJECT:` mirati e le direttive `*_OR_CREATE` esistenti. Non usare una direttiva `CREATE:` autonoma. Preservare chiavi, corpi, scope, condizioni, effetti, valori e ordine delle operazioni sulla stessa chiave. Non eliminare iniezioni ripetute presumendo che siano duplicati innocui. Verificare che le rinomine non ripristinino obiettivi di guerra vanilla prima esclusi.
