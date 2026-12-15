# Phase 06 — native discovery and gap assessment

Date: 2026-12-15. P15–P16, handbook v2.0. Baseline: all 12 MVP authored, 0/170 behavioral cases run. No host installation, activation, outcome, token cost or latency benchmark. Sources S145–S151 in central ledger; documentary only.

| Source | Documented mechanism | Unresolved evidence |
|---|---|---|
| [Agent Skills specification](https://agentskills.io/specification) | Name/description, progressive disclosure and optional resources | Custom lifecycle/dependency semantics not defined by portable format |
| [OpenAI skill eval guide](https://developers.openai.com/blog/eval-skills) | Explicit/implicit activation and outcome checks | Actual selection/false positives for these 12 packages NOT RUN |
| [Claude Code skills](https://code.claude.com/docs/en/skills) | Native discovery, nested scopes, invocation controls | Same tasks and exact host version NOT RUN |
| [GitHub Copilot skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) | Prompt/description-driven skill choice | Same tasks and exact host version NOT RUN |

Other planned hosts (Antigravity, Cursor, Gemini CLI, Windsurf, Cline, Roo Code): previous documentary ledger retained; Phase 06 live comparison NOT RUN. No claim they lack capabilities. Native/manual stays default. Host-specific behaviors, permissions and discovery differ; no evidence that a lexical router improves their selection.

Concrete repository gap: the current validator checks the full catalog graph and lifecycle and produces an index, but has no explicit selected-subset topological preflight. Seven mandatory MVP edges, all targets draft, make a plan-only inspection useful for maintaining and reviewing selections. An opt-in marker-only context probe provides reproducible presence observations for explicitly named scopes without reading file content. This is a limited contributor diagnostic, not evidence of native failure. No automatic context ingestion or intent routing justified.

Decision: defer full FR-018/019 and FR-020–022 under ADR 0007. Add narrowly scoped optional diagnostics under FR-017, not a runtime replacement. See ADR 0009 and docs/phase06-diagnostics.md. To reconsider: run frozen labeled cases on actual authorized hosts, record native/manual baseline and proposed approach with exact model/host/config, expected vs actual selected sets, behavior and safety, precision/recall, abstentions, token/context and latency distributions, incremental value and costs. Include ambiguous, mixed-stack, no-selection, malicious instructions, conditional/conflict cases and hold unsafe results. Do not compare explicit user-supplied IDs to native prompt selection as equivalent. No full routing precision/recall claimed.
