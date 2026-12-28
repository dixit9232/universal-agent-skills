# ADR 0013 — Local multi-agent installer preview

Status: implemented preview, 2026-12-19. Supplements ADR 0008 and ADR 0012; does not change skill maturity, release gates, rights, validation or native-host claims. Baseline commit `10c32db63b292897a2c78b085a481cd722f019c8` plus R08 working changes.

## Context and decision

The owner requested a universal installation system for developers to install, update and remove individual skills or the complete collection across preferred AI coding agents. The upstream `ui-ux-pro-max` project uses a Node CLI with bundled templates and fixed-directory update/uninstall. Our repository already has Python local tooling, canonical validation, a deterministic registry, a manual-first release scope and no validated skills.

Add a local Python installer preview in `tools/installer.py` with data adapters in `installer/agents.json`, exposed through `python -m tools.uas install|update|uninstall|list-agents`. It reuses the existing validator and standard library, adds no runtime or paid service, and never publishes or promotes content.

The installer copies only the agent-facing projection (`SKILL.md` and `references/`), records per-file SHA-256 ownership in `.uas/install-state.json`, supports dry-run, conflict detection, safe rollback, dependency closure and shared-root ownership. Draft skills require explicit `--include-drafts`. No host configuration is edited and no network request is made.

## Alternatives

- **Add a Node/npm CLI like upstream:** rejected for this milestone. It duplicates the local Python toolchain and requires a published package/release that is not authorized.
- **Copy fixed directories and remove them by path:** rejected. It can delete user edits or unrelated files and cannot handle shared roots or per-skill updates safely.
- **Fetch release archives from GitHub:** rejected while release packaging, rights and independent gates are open; it also introduces network and provenance risk without a release candidate.
- **Block installation until all skills are validated:** rejected for a local preview because it would make the requested feature unusable; instead require explicit draft opt-in, keep maturity unchanged and preserve NO-GO.
- **One hard-coded skill:** rejected. The request covers individual skills and the full collection across multiple agents.

## Consequences and boundaries

- Agent mappings are adapter metadata with documentation status. They are not certified native discovery. Host installation and behavior remain **NOT RUN**.
- All 12 skills remain drafts and release remains **NO-GO**. No package, tag, publication or deployment is authorized.
- `update` refreshes from a checked local source checkout. Remote update, signed distribution and package-manager publishing remain R09/R10 release work.
- Tests cover local projections, closure order, conflicts, symlink rejection, rollback, shared roots, ownership state and CLI behavior. Actual Windows/macOS host discovery and exact-candidate CI remain NOT RUN until executed.
- Future packaging must preserve the canonical projection, ownership boundaries and release gates; adding an agent requires adapter data and tests, not silent support claims.
