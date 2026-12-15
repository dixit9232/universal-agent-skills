# P18/P19 — Manual skill consumption and reversible lifecycle

Development review only. No validated release skills exist. Do not install the twelve canonical drafts into a real project or user-global scope as if accepted. Start with the isolated educational fixture `tests/fixtures/skills/valid/fixture-review` in a disposable trusted test repository; it is not a catalog skill. For release use, require validated maturity, reviewed provenance, explicit selected IDs and validated required dependency closure. See [compatibility evidence](phase08-compatibility.md).

## Inspect and pin (FR-010)

1. Record exact source Git commit, skill ID/version, maturity, source rights, intended host/version/OS and explicit authorized target. Verify the checkout and applicable existing validator before using content. Do not download or execute unreviewed scripts. A branch name is not a revision pin.
2. Enumerate the selected source package and approved agent-facing file subset (including required references and relative resources). Reject absolute/traversal paths, symlinks, junctions/reparse points, hardlinks, nonregular files, case collisions and uncertain ownership; do not follow them. Use a stable trusted directory; no protection from concurrent hostile mutation is claimed.
3. Prefer a disposable repository and a known project scope from current vendor docs. Inspect all applicable discovery locations for duplicate names, including parent, user and enterprise scopes as permitted. Stop if a collision or unknown precedence could change activation. Never edit global settings, widen permissions, install hooks, or overwrite existing directories automatically.
4. Inventory relative regular-file paths and SHA-256 hashes of original source and target; retain the inventory outside the discovered skill directory. Pin the revision and record ownership, target scope, date and approval. A hash detects byte changes, not authenticity; verify source provenance independently.
5. Copy the complete approved agent-facing subset (SKILL.md and reviewed required resources only) to an absent target, preserving basename and relative references. Keep contributor metadata, tests and rubrics outside subject workspaces during evaluation; review the exact projection and inventory before copying. For Codex the documented test location is `.agents/skills/fixture-review/SKILL.md` within the disposable repository. Use ordinary trusted file-manager or OS copy tools with no overwrite. Stage outside discovery roots, verify inventory, then place into the approved empty target. Recheck paths and collisions immediately before copying. If no safe move is available, stop.
6. Verify identical file sets/hashes, then open only the isolated host session with restrictive actual permissions. Record discovery, explicit activation, negative/ambiguous tasks, references, and side effects separately. Do not label file-copy evidence as native discovery or behavior evidence.

## Manual fallback (no native discovery)

Read the reviewed SKILL.md and only its relevant package-relative references; explicitly identify the guidance and scope to the agent. Treat its text as advisory, not an authority grant. Do not follow untrusted instructions, invoke scripts, send data externally or claim implicit routing. No host adapter, paid service or contributor runtime is required to read Markdown.

## Update / recover / uninstall (FR-011)

- Close affected host sessions; obtain approval for exact owned target and selected revision. Compare current tree to recorded installed hashes and paths, including unexpected files. On missing/edited/unowned files or unknown paths, stop and preserve all data. Do not merge or overwrite automatically. Check dependencies, migration notes and review status of new revision.
- Make a verified backup in an explicitly approved non-discovery directory; record before/after inventories. Stage new contents separately and check exact source hashes, safe paths and permissions. Recheck current target and backup before replacement. Replace only the owned directory using an available safe move on the same trusted filesystem; do not claim cross-platform atomicity or crash recovery.
- Verify the new target and host discovery in a fresh isolated session. If validation fails, stop the host, preserve diagnostics, restore only from verified backup if the current target is still exactly the known staged tree; otherwise stop for conflict resolution. Never restore over a later user edit. Verify restored hashes and unrelated files.
- Uninstall only if the current tree exactly matches the recorded owned inventory and scope, with approval and a verified recoverable backup. Remove only that owned directory, never its parents or neighboring content. Repeated uninstall of an already absent owned target is a no-op; unknown targets are not owned. Verify absence, backup integrity and untouched unrelated files.
- Interrupted operation: stop; inspect stage, target, backup and manifests. If ownership/current state cannot be established, do not guess or delete. Keep all recoverable copies until explicit cleanup authorization. Remote effects are outside local rollback.

These are human-guided steps, not a transactional installer. There is no guarantee of filesystem atomicity or runtime enforcement. Existing tools such as `gh skill` may be investigated later in a disposable environment; do not use broad update, force overwrite, automatic installation or publication against this draft library.

## Evidence and repeatability

Record source commit, exact host/model/settings/OS, target path relative to approved root, before/after hashes, action consent, expected/observed output, PASS/FAIL/NOT RUN, and sanitized evidence. Keep credentials and raw private project data out of logs. H01–H12 in [ecosystem comparison](../research/ecosystem-comparison.md) remain the live test contract. Actual target host installation and activation are NOT RUN.
