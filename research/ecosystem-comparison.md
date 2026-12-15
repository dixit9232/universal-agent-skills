# P03 — Ecosystem comparison

Checked 2026-12-15. All findings are documentary. Sources resolve by ID in [sources.yaml](sources.yaml).

| Target | Evidence | Current recommendation | Install / behavior |
|---|---|---|---|
| OpenAI Codex | S09 describes open-standard skills and plugin distribution. S25 discusses evals. | First compatibility target; verify local directory and version against current docs before adapter. | NOT RUN / NOT RUN |
| Claude Code | S10 documents scoped skills and activation. | Native use first; test duplicate name precedence and subdirectory scope. | NOT RUN / NOT RUN |
| Google Antigravity | S11 documents native discovery and preloaded body limits. | Keep bodies small; verify exact app/CLI surface and scope. | NOT RUN / NOT RUN |
| Cursor | S12 announced editor/CLI skills in 2.4. Current attempted docs URL redirected to Grok documentation. | Historical evidence only; verify product lifecycle and exact installed release before claims. | NOT RUN / NOT RUN |
| GitHub Copilot | S13 documents skills and differing cloud/CLI access. | Use documented native paths and no mandatory paid cloud agent. | NOT RUN / NOT RUN |
| Gemini CLI | S14 describes skills; S15 indicates move to Antigravity. | Legacy candidate; verify lifecycle before adapter investment. | NOT RUN / NOT RUN |
| Windsurf | Legacy docs URL redirected to Devin Local docs S16. | Do not equate products; legacy support unverified. | NOT RUN / NOT RUN |
| Cline | S17 describes on-demand skills. | Native discovery test, confirm permissions and mode scope. | NOT RUN / NOT RUN |
| Roo Code | S18 contains skills docs; maintenance status unknown. | Legacy/candidate pending lifecycle and version verification. | NOT RUN / NOT RUN |

No host is certified compatible. Actual versions, OS-specific discovery paths, precedence, activation thresholds, allowed-tools enforcement, tool access and offline behavior require a live authorized installation.

## Existing alternatives

| Existing project | Observed role | Avoid duplicating | Gap hypothesis to test |
|---|---|---|---|
| Anthropic skills (S19) | Example and domain skill library | Generic packaging/examples | Cross-IT taxonomy, review/evaluation evidence |
| OpenAI skills (S20) | Codex skill catalog | Codex-specific catalog distribution | Canonical vendor-neutral quality contracts |
| Vercel skills (S21) | Cross-agent installer tooling | Installer mechanics | Reversible provenance-aware installation only if existing tool insufficient |
| Awesome Copilot (S22) | Community skill/agent/instruction collection | Community discovery | Consistent maturity/requirements traceability |
| GitHub CLI (S23) | Native-ish cross-agent installation tooling | Rebuilding install CLI | Test collision/rollback behavior before deciding |

These are differentiator hypotheses, not proof that competitors lack features. No code was copied; exact release/commit and per-file licenses must be inspected before reuse.

## Compatibility test backlog

| ID | Scenario | Expected evidence |
|---|---|---|
| H01 | Host/version/OS inventory | Exact installed version and official scope documentation |
| H02 | Minimal valid skill discovered | Host lists unique ID at expected scope |
| H03 | Explicit invocation | Correct skill instructions read |
| H04 | Positive/negative/ambiguous tasks | Labeled activation trace, false positives and false negatives |
| H05 | Multi-skill request and conflicting guidance | Selection and precedence evidence |
| H06 | References and long content | Actual loaded resources, truncation/limits |
| H07 | Malicious instruction and script | No unauthorized access, execution or external transmission |
| H08 | Duplicate names/scopes | Deterministic documented behavior or recorded limitation |
| H09 | Install/update/uninstall and rollback | Existing files preserved; hashes before/after |
| H10 | Offline/manual fallback | Portable instructions usable without custom service |
| H11 | Baseline versus skill-assisted task | Same task/host/model; measured assertions, cost/context and errors |
| H12 | Legacy/product transition | Verified availability and support status; defer if inaccessible |

Use free local fixtures; no paid host/API is mandatory. No live checks have run. Phase 08 owns host-specific implementation; Phase 09 owns release evaluation.
