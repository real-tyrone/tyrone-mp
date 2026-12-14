# Phase 9: Tyrone agent integration (v0.3)

## Purpose

Reduce repeated user correction requests. An ordinary game change must use the relevant rules, verified source evidence and approved style examples, then receive final static validation. Optimize total task cost and correctness, not a minimum-token target. Use no other LLM, embeddings, cloud index, or automatically delegated agent. The performance reviewer is a separate, final, read-only procedure, particularly on request.

## Integration order (local PC)

1. Extract the latest consolidated bundle into the AIDOCS checkout. Inspect Git status and preserve independent edits. Do not copy the bundle into the playable mod. Review the current `AGENTS.md` and `.codex/conventions.md`, including any changes since this package was prepared. The proposed `.codex/AGENTS.router.md` must retain the current permanent policy. It refers to the previous policy for detailed instructions.
2. With the owner's authorization, run `python -m tools.tyrone_mcp.install --apply-router`. This saves the old `AGENTS.md` byte-for-byte as `.codex/AGENTS.detailed.md`, then activates the concise router. It refuses to overwrite a conflicting archived policy. The ZIP does NOT overwrite the existing root AGENTS.md or Codex config. Review the migration diff, and preserve any new policy that does not fit the proposed router. The seven `.agents/skills/*/SKILL.md` files refer to the existing guides, not duplicate copies.
3. Merge `.codex/tyrone-mcp.toml.example` into the actual `.codex/config.toml` (or approved local Codex configuration). Adjust the paths and Python executable; do not overwrite other MCP servers or settings. Codex loads project config for trusted projects. Restart/reload Codex if necessary and verify that the `tyrone` server and the seven skills are available. If project-scoped configuration is unsupported in the installed client, use its documented user-level configuration. Do not weaken global permissions.
4. From the AIDOCS root, run `python -B -m tools.tyrone_mcp --fetch-api`. This is a one-time network fetch from pinned Modding Digests commit d77a1c02e69ce377d9d2a613118f5b29c266a165, verified by Git blob SHA-1 for each file. It also builds the index. The local cache is outside the mod, per checkout and game path. Alternatively run `--index` offline (vanilla/mod/docs still available; API unavailable until fetched). Use `--index --force` to recover freshness if metadata is preserved by a file copy. Do not commit the SQLite database, dumps, or vanilla files. Python 3.11+ standard library only; SQLite is included with normal CPython.
5. Finish the target-version vanilla pattern verification and Tiger migration first. Install and review the whole protected framework (including Phase 9 and any Phase 10 changes) **before creating the initial baseline**. The baseline binds a policy hash; later policy migrations require owner review. The phase 7 trusted reference must be an owner-approved immutable Git commit, not automatically selected HEAD. Inject `TYRONE_TRUSTED_REF` into the launching environment or external trusted validator. The MCP config allows forwarding this variable but does not choose its value. Do not generate or commit the baseline without owner approval. For definitive enforcement, run the validator from independently trusted code with an externally pinned reference, not from agent-controlled code. A normal local process is not an OS security boundary; instructions and policy comparison cannot prevent all tampering by a process with write access.
6. Run `python -m unittest discover -s tests/lint -v` and `python -m unittest discover -s tests/mcp -v`. Test a real Codex session with exact lookup, an applicable Golden example, an edited-file refresh, and a final real Tiger + baseline scan. Do not equate fixture/protocol tests with a successful target integration. Phase 10 evaluates behavior and correction rate.

## Tool catalog

Nine tools, deliberately consolidated instead of fourteen separate operations. Every result is bounded; request only needed results. The server uses MCP JSON-RPC stdio, with a small standard-library implementation of initialize/ping/tools/list/tools/call and no remote listener. It supports the listed protocol revisions through 2025-11-25; live Codex negotiation is a local acceptance test. It does not expose a shell or filesystem write operations. Cache refresh and validation can update local derived data or use temporary directories, not game scripts.

| Tool | Purpose |
| --- | --- |
| refresh_index | Refresh incremental mod, vanilla, docs and verified API index. Use once at task start and after edits when needed. |
| lookup_definition | Exact identifier lookup by source/category, including mod/vanilla candidate comparison and localization keys. Preserves duplicate/override entries and source line ranges. |
| lookup_api | Exact effect, trigger, modifier, scope, event target, on_action, custom localization or data function documentation. |
| find_references | Bounded lexical hits, including vanilla usage examples; page with offset. Not a complete dynamic call graph. |
| search_examples | Golden Dataset, Pattern Library and guide rules using deterministic keyword ranking and exact IDs. |
| read_source | Expand indexed path excerpts by line number; cannot open unindexed paths. |
| lookup_asset | Find indexed texture/asset paths. Not proof of GUI icon mapping. |
| validate_repository | Run the existing full-snapshot CLI with fixed full/diff/staged mode. Uses owner-pinned reference for diff/staged. No baseline write. |
| get_validation_report | Page the last session's report; prioritize new and worsened regressions. Use full CLI JSON if complete detail is needed. |

## Examples of calls (arguments only)

- `lookup_definition`: `{"key":"je_tyr_mass_consumption","kind":"journal_entries"}` (example identifier: verify real key).
- `lookup_api`: `{"key":"enact_law","kind":"effect"}`.
- `find_references`: `{"key":"GetPeriodicProgressBreakdown","source":"vanilla","limit":5}`.
- `search_examples`: `{"query":"GD-INF-001","collection":"golden","limit":1}`.
- `search_examples`: `{"query":"BAR-LOC-002","collection":"rule","limit":2}`.
- `validate_repository`: `{"mode":"diff"}`. Run at completion, not after every small edit.

## Evidence and boundaries

The index is deliberately lexical, not a complete Clausewitz parser. It indexes loose text files and asset paths in selected game directories, top-level block definitions (and scalar script values), localization keys, and approved documentation records. It does not resolve every DLC archive, parameterized key, effective database merge or dynamic scope. An empty lookup is not evidence that an engine operation is unsupported. Inspect source and Tiger for authoritative technical conclusions; use direct local search for nested definitions, complex references and anything not indexed. The API docs provide documented signatures, not execution semantics. A modifier's definition is not runtime verification. Golden Dataset style approval is not game syntax certification. The server reports version mismatch, missing or rejected dumps and skipped files. The cache uses file size/mtime for incremental refresh; explicit force refresh rereads source. The validation path remains independent of cache and runs the existing full snapshot validator. The server cannot make an incomplete/provisional Tiger scan pass. API manifests are pinned to 1.15.3 and must be deliberately updated when the game target changes. Do not silently use older versions.

## Sources

- Codex skill layout: https://developers.openai.com/codex/skills (repository `.agents/skills`, name and description, progressive disclosure).
- MCP settings: https://developers.openai.com/codex/mcp and https://developers.openai.com/codex/config-reference (stdio command/args/cwd/env/env_vars, startup and tool timeouts).
- Pinned API source: https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/tree/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs
- Existing AGENTS.md reviewed at blob `6411b13a2d39ebc4cea5f9131770e5ce6f52d327` on Tyrone main. Re-read the actual current checkout before activation.

## Local acceptance criteria

The router preserves the previous binding project policy; skills are discovered and loaded by task; target sources are indexed without publishing game files; Codex can call all nine tools; index refresh handles changed/deleted files; API hash verification and version mismatch fail visibly; no unauthorized suppression or baseline update is available; real final validator output is accurately reported; an explicit performance request activates Phase 8 only at final review. Tests must include actual Tyrone and target vanilla before declaring deployment complete. A safe fallback to direct file search and CLI validation must remain available when MCP fails.
