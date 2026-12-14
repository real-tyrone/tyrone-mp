# Installation and handoff (Phase 11)

## Owner's minimal workflow

1. Save `Tyrone_MP_AI_Framework_Final.zip` on the PC with the AIDOCS Git checkout and Victoria 3 1.15.3. Leave the ZIP outside the mod checkout. Open Codex in `tyrone-mp-AIDOCS` (not the playable mod).
2. Give Codex the archive path or attachment and the bootstrap prompt in the chat. The full instructions are in `docs/MASTER_IMPLEMENTATION_PROMPT.md` inside the ZIP. Codex extracts, verifies and installs the package, performs the actual migration and local tests, and fixes infrastructure problems. No manual copying of individual folders or command-by-command installation is expected.
3. Approve only the required owner gates: trusted validator certification, scoped local commits and baseline approval using the concrete immutable commit SHAs and scan evidence. Client trust/restart or dependency privileges may also require the owner's action. Do not authorize a blanket push, gameplay changes or changes to the playable mod. The baseline cannot honestly be preapproved without its real data. The agent should consolidate approval requests where possible and finish all independent work first.

After acceptance, use Codex normally. No benchmark or new pre-commit hook is required. The optional real-use review is after several days of actual work, when requested.

## Entry points for the agent

- [Master execution instructions](MASTER_IMPLEMENTATION_PROMPT.md)
- [Roadmap and deliverables](ROADMAP.md)
- [Initial installation acceptance](evaluation/initial_acceptance.md)
- [Real-use review](evaluation/real_use_review.md)

Expected checkout: `C:\Users\goria\Documents\Paradox Interactive\Victoria 3\mod\tyrone-mp-AIDOCS`.
Expected game root: `F:\SteamLibrary\steamapps\common\Victoria 3`. Use the actual verified 1.15.3 installation.

The archive contains the prepared framework, not the game or the compiled Rust validator. It is not a certified working installation. Source download/build, target static verification, real Tiger and client checks, and trusted baseline creation must occur locally. It intentionally does not overwrite the root AGENTS.md or the live Codex config. Preserve existing independent changes. No commit/push is performed by the package itself.

`MANIFEST.sha256` lists SHA-256 hashes of all other archive members. Verify the archive before merging. It is a consistency check, not a cryptographic signature of owner approval. Do not commit the manifest from the archive as a changing operational input. Keep mutable setup status, logs, evaluation records and ZIP outside the protected checkout. Use a sibling `tyrone-mp-AIDOCS-setup` directory or another owner-accessible location.
