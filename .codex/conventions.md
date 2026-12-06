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
