# Installer research — `ui-ux-pro-max` (2026-12-19)

Source: <https://github.com/nextlevelbuilder/ui-ux-pro-max-skill>, shallow clone checked 2026-12-19 at commit `babcba7506f82f64221d38b2899698dcd046bced` (2026-12-18T23:04:34+07:00). License observed: MIT (`LICENSE`, copyright 2024 Next Level Builder). This is reference analysis only. No upstream code, data, fonts or scripts were copied into this repository, and no upstream script was executed. The upstream npm package version observed in the repository is not evidence of the current public npm release.

## 1. Architecture and distribution mechanism

The project distributes one design-intelligence skill and six sibling sub-skills through three channels:

1. **Node CLI package (`ui-ux-pro-max-cli`)** with the `uipro` binary. The package contains built CLI code (`dist`) and bundled assets (`assets`): base Markdown templates, 26 platform configuration files, Python scripts, CSV data and reference material. The CLI generates platform-specific skill files from bundled templates.
2. **Claude Code plugin marketplace** through `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json`. The repository root is the plugin source and `.claude/skills/` supplies the skills. Agent-agnostic clients can use `.agents/plugins/marketplace.json`.
3. **Legacy GitHub release ZIP** through `uipro init --legacy`, downloading the latest release asset and extracting it into a temporary directory before copying folders. Template generation is the default path.

The content pipeline keeps source data, scripts and templates in the repository, then `cli/scripts/sync-assets.mjs` mirrors them into `cli/assets/`. `check:assets` detects drift. The CLI package uses `commander`, `chalk`, `ora` and `prompts`; the skill's search scripts require Python 3 and use only the standard library. The repository also contains release automation for npm and GitHub Releases and a `gh skill install` instruction in the README.

## 2. Directory structure and install layout

Repository-level structure:

- `.claude/skills/`: seven skill directories in the checked-out repository: the orchestrator `ui-ux-pro-max` plus six sibling skills (`banner-design`, `brand`, `design`, `design-system`, `slides`, `ui-styling`).
- `src/ui-ux-pro-max/`: content source for data, scripts and templates, according to the contributor guide.
- `cli/src/`: TypeScript commands and utilities. `cli/src/commands/` has `init`, `update`, `uninstall` and `versions`. `cli/src/utils/` has detection, ZIP extraction, GitHub release access, logging and template generation.
- `cli/assets/templates/platforms/*.json` and `cli/assets/templates/base/*.md`: platform layout data and shared skill text.
- `cli/assets/data/` and `cli/assets/scripts/`: bundled CSV data and Python search/design-system scripts.
- `cli/tests/e2e/`: Playwright tests for detection, dry-run, force/user skills, platform layouts, legacy cleanup and reliability.

Generated install layout for a normal platform is:

```text
<base>/.claude/skills/ui-ux-pro-max/
  SKILL.md
  data/
  scripts/
  references/ (depending on rendered skill content)
<base>/.claude/skills/<sibling-sub-skill>/
  SKILL.md
  ...
```

The template renderer builds frontmatter, injects the skill description, includes or omits the quick-reference block, and resolves script paths for local versus global installs. Data and script copying is separate from the rendered `SKILL.md`; the installer writes `SKILL.md` last so an interrupted copy can be retried. Some platforms use a different layout: Kiro uses `.kiro/steering/...`; Amazon Q uses `.amazonq/rules/ui-ux-pro-max.md` plus a data directory; AutoClaw uses `skills/` locally and `~/.openclaw-autoclaw/skills/` globally. Copilot global installs use `~/.copilot/skills/`.

## 3. Installation process and CLI commands

Observed commands in `cli/src/index.ts`:

- `uipro init [--ai <agent>] [--force] [--offline] [--global] [--token <token>] [--dry-run]` (the source also accepts a hidden legacy path through `initCommand`). Without `--ai`, it detects common project markers or prompts.
- `uipro versions [--token <token>]`: queries GitHub releases.
- `uipro update [--ai <agent>] [--global] [--token <token>]`: checks the latest release, may run `npm install -g ui-ux-pro-max-cli@latest`, then refreshes installed skill files or asks the user to rerun `init --force`.
- `uipro uninstall [--ai <agent>] [--global]`: detects or prompts, confirms, then removes fixed skill directories, bundled sibling sub-skills and known legacy layouts.

`init` has three paths: template generation (default), bundled-asset copy in legacy mode, and GitHub ZIP download in legacy mode unless `--offline`. `--dry-run` computes actions without writing. `--force` allows overwriting; without it, an existing `SKILL.md` causes a skip. The installer copies data and scripts before writing the rendered skill file. `--offline` is described as a compatibility flag because default template installs already use bundled assets.

Detection checks common project folders such as `.claude`, `.cursor`, `.windsurf`, `.agents`, `.github` markers, `.kiro`, `.roo`, `.opencode`, `.gemini` and others. Shared `.agents` detection suggests one of the shared agents rather than listing every product. `--ai all` deduplicates platforms whose generated skill file path is identical.

## 4. Agent compatibility in the upstream templates

The 26 platform templates cover `antigravity` (via `agent.json`), `amazonq`, `augment`, `autoclaw`, `claude`, `codebuddy`, `codewhale`, `codex`, `continue`, `copilot`, `cursor`, `droid`, `gemini`, `kilocode`, `kimi`, `kiro`, `minimax`, `openclaw`, `opencode`, `qoder`, `roocode`, `trae`, `universal`, `warp`, `windsurf` and `zcode`. The CLI `AI_TYPES` list has these 26 concrete names plus `all`. Most use `<root>/skills/<skill-name>/SKILL.md`; shared Agent Skills locations use `.agents/skills`. Several entries are legacy, unverified or platform-specific. The README also names AdaL and other compatible agents not present in the platform template list.

Strengths: broad explicit mapping, separate project and global roots, shared-root deduplication, dry-run, legacy layout cleanup, user-skill protection for one sub-skill (`author: claudekit` check), and a contributor drift check for bundled assets.

Limits found:

- The repository has no per-file ownership manifest. Uninstall normally removes fixed skill directories; `--force` overwrites; updates depend on removing or overwriting known paths.
- `uipro update` shells out to a global npm install and then asks for a separate `init --force`. It is not a self-contained local transaction, and no rollback/backup is described.
- Skill metadata, data and scripts are bundled into one package. There is no multi-skill dependency graph, per-skill version selection or closure validation.
- Agent paths differ in how well they are verified; some are historical or marked partial/legacy in this repository's host evidence. A template mapping is not native discovery evidence.
- Installation is tied to Node/npm for the CLI and Python 3 for the skill scripts. Normal repository validation is network-independent, but CLI release checks and ZIP mode use GitHub.

## 5. Dependency management and update workflow

The upstream CLI has npm runtime dependencies and Playwright/TypeScript/Bun development dependencies. The installed skill's Python search/design-system scripts are standard-library only. There is no dependency resolver between skills: one init installs the orchestrator plus all bundled sibling sub-skills. The CLI's offline/asset check avoids drift between source content and bundled assets, but updates are package-level rather than per-skill.

The update path is:

```text
uipro update
  -> fetch latest GitHub release
  -> if newer: npm install -g ui-ux-pro-max-cli@latest
  -> ask user to run uipro init --ai <agent> --force [--global]
  -> if current: refresh installed skill files from the installed CLI package
```

Uninstall uses fixed directories derived from platform configuration and known legacy folders. It prompts for confirmation and removes the orchestrator plus sibling sub-skills. There is no hash check to prove that the current target still matches what the installer wrote.

## 6. Approach adopted for Universal Agent Skills

The preview installer in `tools/installer.py` and `installer/agents.json` uses the same useful ideas in a Python-first, local-first design:

- **Validation before installation:** reuse the canonical validator and registry; refuse invalid source repositories before writing.
- **Agent-facing projection only:** install only `SKILL.md` and files under `references/`. Keep `skill.yaml`, tests, fixture data and review metadata outside agent discovery roots.
- **Modular adapters:** JSON adapter records for nine agents and aliases, project/global roots, documentation status and source references. Shared `.agents/skills` roots are grouped and deduplicated.
- **Per-file ownership:** `.uas/install-state.json` outside agent roots records root, agents, skill versions, maturity and SHA-256 for every managed file.
- **Safe install/update/uninstall:** dry-run, symlink/reparse/hardlink rejection, case/path checks, conflict detection for unowned or edited files, no deletion of unrelated files, shared-root handling, and rollback on write failure.
- **Dependency handling:** required dependencies are included in dependency-first order by default; `--no-dependencies` opts out. Conditional dependencies are not installed automatically.
- **Draft protection:** all current skills are drafts, so `--include-drafts` is required. No release skill is promoted and no publication is authorized.
- **Local update:** update refreshes from a checked canonical checkout; it does not fetch from GitHub, run a global package manager, or edit host configuration.
- **Cross-platform path handling:** uses `pathlib`, validates relative POSIX paths, rejects reserved names and links, and avoids shell execution. Native host discovery remains **NOT RUN** and is not claimed.

Remaining gaps are release packaging, signed/downloadable distribution, remote version updates, source rights/notice clearance, independent review and actual host discovery tests. They stay on the release gates; this installer is a preview qualification candidate, not a production release.
