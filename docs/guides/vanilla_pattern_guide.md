# Vanilla pattern guide

Status: consolidated research protocol. The verified Pattern Library is not yet populated.

## 1. Required method

Treat the installed target-version game files as the source for exact native syntax. Treat external guides as research leads. Do not copy syntax from another Paradox game. Do not claim that syntax is native only because the parser accepts it.

1. Identify the exact display or behavior the task requests.
2. Find a matching vanilla object, not just an object with a similar name.
3. Read the full necessary block and its dependencies.
4. Identify the scope, type, localization, data binding and GUI call site.
5. Copy the required structure.
6. Replace only identifiers, values and content that the task needs.
7. Compare the result to the original structure.
8. Report differences and their purpose.

### VAN-LOC-005: Unverified syntax protocol (required)

1. Search the Vanilla Pattern Library if available.
2. Search installed vanilla files for the target game version.
3. Search existing Tyrone implementations.
4. Consult reliable technical documentation.
5. Examine relevant implementations in established mods.
6. Verify external patterns against the target version.
7. Use a verified fallback if it satisfies the requirements.
8. Request user guidance for the affected part if no verified solution satisfies the requirements.
9. Record newly verified patterns and their evidence.

Do not invent syntax, functions, scopes, identifiers or asset paths. Do not treat an unverified pattern as confirmed. Label custom implementations as custom. Continue independent verified work where possible. Do not silently substitute a less functional design. If a source is unavailable, record the limitation and use the next available source. Do not claim that a search or test occurred if it did not occur.

## 2. Structural fidelity

Preserve the order of instructions when it affects behavior. Preserve nesting, operators, scope transitions, argument types and formatter tags. Preserve the native method that produces a tooltip. Do not substitute manually authored text for a native effect preview. Do not change a dynamic reference into a hard-coded number unless the task requires it.

The comparison can ignore whitespace and comments. The comparison must not ignore a changed operation, wrapper, scope, tag, or call. If the user requests literal formatting fidelity, preserve formatting too.

## 3. Evidence record

Record the game version, source type, exact relative path, object or widget ID, relevant structure and allowed changes. Record the target mod path. Mark evidence as one of: verified source, verified static structure, verified runtime, or unresolved. A source match is not runtime proof. Record the actual check and its limitations. For external references, record the source URL and revision.

Do not record a reference that you did not inspect. Do not add large copies of proprietary vanilla files to the repository. Store references and minimal necessary examples consistent with the applicable license.

## 4. Patterns to collect

Collect these patterns only after you verify them in the target game version:

| Pattern | Required evidence |
|---|---|
| Native effect tooltip | Script effect and displayed preview path |
| Native modifier tooltip | Modifier definition, scope, formatting and use |
| Progress bar breakdown | Bar definition, change descriptions and host widget |
| Inline hover or game concept | Localization, concept definition and caller context |
| Disabled button requirement | Control, trigger, preview and execution scope |
| Conditional localization | All text variants and relevant scope guards |
| Dynamic numeric display | Source value, data function, type and format |
| Localization scope exposure | Producer, scope, lifetime and preview evaluation context |
| Numerical formatter | Value type, precision, unit, sign and abbreviation |
| Text format and icon tags | Identifier, placement, opening and closing syntax, semantic role |
| Concept and scope links | Target, alias or plural syntax, context and fallback |
| Grouped triggers and effects | Iterator, filter, quantifier, weighting and native display |
| JE completion preview | Event preview, modifiers, duration and conditional outcomes |
| Scaled JE modifier | Attachment, scale source and native display |
| Segmented and simple bars | Host widget, threshold behavior and drift |
| Cooldown display | Individual or shared cooldown, remaining duration and disabled state |
| Random and conditional effect previews | Native probabilities, active branches and scope |
| Custom localization reuse | Existing function or key, caller and grammar |
| Calculated custom action effect | Shared formula source and dynamic parameters |
| Nested tooltip | Host, primary and secondary tooltip, native link behavior |

No pattern in this table is marked runtime-verified by this guide set. The local game installation is not available in the drafting session.
