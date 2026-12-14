# Event text guarantees

Status: required guarantee procedure. No per-chain guarantees have owner approval yet.

## 1. Rule (required)

Write a statement as a fact only if the script guarantees the statement for every path that uses that localization key. Use a conditional text variant when the fact is true for only some paths. Remove the detail if you cannot verify it.

A guarantee is a fact supported at the time the game displays the text. A prerequisite that existed earlier is not necessarily a current guarantee. A nonzero event weight is not a hard condition. A law can be present without its normal unlocking technology if another mechanism gives the law to a country.

## 2. Trace the paths

1. Find the event or journal entry that uses the key.
2. Find every caller of the event.
3. Read the direct trigger and caller conditions.
4. Read referenced scripted triggers and relevant effects.
5. Check delayed execution and the existence of saved scopes.
6. Check each description variant and each option condition.
7. Record facts common to all paths for that key.
8. Record facts that apply only to a conditional variant.

If you cannot trace a path, mark the guarantee as unknown. Do not treat unknown as guaranteed. Apply DYN-LOC-002 to optional scopes. Use a truthful institutional fallback where appropriate. Apply EVT-LOC-006 to flavor: use plain dynamic names, not interactive links.

## 3. Facts to verify

| Category | Possible false assumption |
|---|---|
| Date and technology | Railways, telegraph or electricity exist |
| Politics | Parliament, election, monarch, cabinet or named office exists |
| Economy | Private banks, wage labor, particular industry or ownership model exists |
| Geography | Recipient has a coast, river, province, named city or colonial territory |
| Religion and culture | A particular faith, title, custom or language applies |
| Diplomacy | A named country exists or is an ally, subject or enemy |
| Military | A war is ongoing or a province is occupied |
| Numbers | Population, price, budget or elapsed years match an authored figure |
| Scope | A saved character or target exists when text renders |

Do not invent an actual quotation, date or statistic. A fictional scene can use plausible details if the game state cannot contradict them.

## 4. Record format

Use one record per event, chain or localization variant when the task needs a durable guarantee record. The example below is a blank template, not an audit result.

| Object or key | Caller and gate | Guaranteed facts | Conditional facts | Unknown or prohibited assumptions | Verified game version / commit |
|---|---|---|---|---|---|
| `<event_id>.d` | `<file and object>` | `<facts>` | `<variant and condition>` | `<facts to avoid>` | `<version / SHA>` |

Update a record when its script changes. Check the actual script again before you rely on an old record. Do not import event guarantees from Timeline Extended: its events and technology tree differ from Tyrone MP.
