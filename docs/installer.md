# Local multi-agent installer preview

Status: **preview qualification candidate**. All 12 canonical skills are drafts. The installer requires `--include-drafts` and never changes skill maturity, IDs or frozen cases. Public release, packaging and native host certification remain **NO-GO / NOT RUN**. See [research](installer-research.md) and [ADR 0013](adr/0013-local-multi-agent-installer.md).

The installer is local and offline. It runs from a trusted repository checkout with the existing Python environment. It copies only the agent-facing projection: `SKILL.md` and files under `references/`. It does not copy `skill.yaml`, tests, fixture records or review metadata.

## Commands

Run from the repository root:

```sh
# List adapter ids, roots and documentation status
python -m tools.uas list-agents

# Install one skill for Claude Code, with required dependencies
python -m tools.uas install --agent claude --skill api-design --include-drafts

# Install only that skill, without adding dependencies
python -m tools.uas install --agent claude --skill api-design --no-dependencies --include-drafts

# Install all skills for every supported agent in the project
python -m tools.uas install --agent all --skill all --include-drafts

# Install globally under the user home directory
python -m tools.uas install --agent codex --skill all --include-drafts --global

# Preview without writing
python -m tools.uas install --agent cursor --skill test-design --include-drafts --dry-run

# Refresh installed skills from the current checkout
python -m tools.uas update --agent claude --include-drafts

# Remove installed skills for one agent (or all skills for that agent)
python -m tools.uas uninstall --agent claude

# Remove all managed installations for all agents in the project
python -m tools.uas uninstall --agent all
```

`--agent` accepts an adapter id, comma-separated ids, aliases such as `claude-code` or `github-copilot`, or `all`. `--skill` accepts a skill id, `all`, or repeated `--skill` options. If `--skill` is omitted, the command uses `all`. `python -m tools.installer` exposes the same commands directly.

## Options

| Option | Effect |
|---|---|
| `--source PATH` | Canonical repository root (default: checkout containing `tools/`) |
| `--project PATH` | Project base directory, or base directory with `--global` |
| `--global` | Use each agent's global root under the base (default base: user home) |
| `--agent ID` | Agent id, alias, comma list or `all` |
| `--skill ID` | Skill id, `all`, repeated or comma-separated |
| `--include-drafts` | Explicitly allow non-validated draft skills |
| `--no-dependencies` | Do not add required dependency skills (install/update) |
| `--dry-run` | Validate and print planned actions; write nothing |
| `--force` | Overwrite or remove managed files that changed after installation |
| `--help` | Show command help |

## Supported adapters

| Id | Project root | Global root | Documentation status |
|---|---|---|---|
| `universal` | `.agents/skills` | `.agents/skills` | documented |
| `codex` | `.agents/skills` | `.agents/skills` | documented |
| `claude` | `.claude/skills` | `.claude/skills` | documented |
| `copilot` | `.github/skills` | `.copilot/skills` | documented |
| `antigravity` | `.agents/skills` | `.agents/skills` | partial |
| `cursor` | `.cursor/skills` | `.cursor/skills` | partial |
| `gemini` | `.gemini/skills` | `.gemini/skills` | legacy |
| `windsurf` | `.windsurf/skills` | `.windsurf/skills` | unverified |
| `opencode` | `.opencode/skills` | `.opencode/skills` | upstream-mapped |

A root mapping is not native discovery evidence. Actual host installation and behavior remain **NOT RUN**. Shared `.agents/skills` roots are installed once and can be owned by several agents.

## Installed files and state

Each selected skill is copied as `<root>/<skill-id>/SKILL.md` plus its `references/` tree. Required dependencies are installed first in dependency order by default. Conditional dependencies are not selected automatically.

Ownership state is stored outside agent discovery roots at `<base>/.uas/install-state.json`. It records the root, owning agent ids, skill version, maturity and SHA-256 of every managed file. Relative POSIX paths only; no timestamps, secrets or absolute paths are stored.

## Safety behavior

- Canonical validation runs before any write. Invalid source repositories stop with no target changes.
- Symlinks, junctions/reparse points and hard-linked target files are rejected.
- Existing unowned files at target paths block installation unless `--force` is given for a planned target file. Extra unowned files inside a skill directory are always preserved and block overwrite.
- Modified managed files block update and uninstall unless `--force` is explicitly given.
- Unrelated sibling files and directories are never removed. Modified files are preserved without `--force`.
- Shared-root uninstall keeps files when another installed agent still owns the root. Partial skill removal from a shared root is blocked; select all skills or all agents.
- Writes use staged temporary files and replacement. Failed writes restore replaced files and remove newly created files.
- No network request, package-manager call, host configuration edit, hook or automatic activation occurs.

Exit codes: `0` success, `1` validation/conflict/refusal, `2` usage or internal error. Error messages use stable prefixes such as `E_RELEASE`, `E_CONFLICT`, `E_PATH`, `E_STATE` and `E_SOURCE`.

## Limitations and next release work

There is no published package, tag, signed archive or remote update endpoint. `update` refreshes from the local `--source` checkout. Installer regression tests use a small valid synthetic source fixture; canonical validation remains covered by the full suite. Native discovery, shell integration, Windows reparse-point tests on a real Windows host, independent review, source-rights/notice clearance and release packaging remain open. Do not present this preview as a validated release.
