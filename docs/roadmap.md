# Universal Agent Skills — Phase-wise roadmap

**Baseline:** 0.0.1-dev · **Initial public target:** v0.1.0 · **Budget:** ₹0 additional mandatory spend

## 1. Delivery method

Work in dependency order. Make routine technical decisions autonomously and log them. Complete source-backed research and architecture gates before bootstrapping code. Start with content-first MVP, and review each batch of at most three new skills. Optional runtime features are deferred unless needed for an approved requirement. Security, review and handoff are continuous rather than end-only activities.

Effort labels are relative planning complexity for a solo maintainer, not delivery dates or promises: S = bounded document/configuration work; M = multi-artifact research or implementation; L = substantial repeated implementation and verification. Research uncertainty and actual access determine the schedule.

## 2. Phase plan

| Phase | Prompts | Effort | Dependencies | Deliverables and gate |
| --- | --- | --- | --- | --- |
| 01 Foundation | P01–P02 | S | None | Master instruction, charter, roadmap, decisions, state. Gate: scope, budget, options, risks and next task documented. |
| 02 Research and catalog | P03–P05 | L | 01 | Standards/ecosystem source ledger; IT taxonomy, gap analysis, catalog and ranked 12-skill MVP. Gate: sourced claims, stable IDs, valid dependencies. |
| 03 Requirements and architecture | P06–P08 | M | 02 | PRD/SRS, traceability, architecture, threat model, ADRs, skill specification and schema. Gate: every MUST testable; critical design risks resolved. |
| 04 Bootstrap and validator | P09–P11 | M | 03 | Core policies, workflows, canonical repo and deterministic registry/validator. Gate: applicable actual structural and adversarial checks pass. |
| 05 Skill development | P12–P14 | L | 04 | Research frontend, author `frontend-accessibility`, review/test, then bounded packs across approved domains. Gate: each accepted skill meets its definition of done and review/test requirements. |
| 06 Context and routing (optional) | P15–P16 | L | 04–05; demonstrated need | Local context contract, router and labeled tests. Gate: deterministic safe selection and measured results, or documented deferral. |
| 07 Workflow engine (optional) | P17 | L | 06; demonstrated need | Plan-only workflow/policy layer, graph and permissions tests. Gate: invalid/unauthorized plans rejected, or documented deferral. |
| 08 Compatibility and lifecycle | P18–P19 | L | 04–05; optional 06/07 as needed | Host capability records, native/manual usage, adapters/CLI only where justified. Gate: separate documentation, install and behavior evidence; reversible lifecycle. |
| 09 Security and QA | P20–P22 | L | Continuous from 04; release gate after 05/08 | Security audit, evaluations, review and remediation. Gate: applicable mandatory tests pass; no critical/high unresolved defects. |
| 10 Docs and release | P23–P24 | M | 05, 08 scope, 09 | Accurate docs, CI, license/notice, changelog, rollback and release candidate. Gate: reproducible checks, verified claims, release go/no-go. |
| 11 Launch and maintenance | P25–P26 | M, recurring | 10; authorization for publication | Evidence-backed demo and launch copy, triage, regression fixes and source updates. Gate: honest claims and safe maintenance. |
| 12 Continuity and recovery | P27–P28 | S, recurring | All phases | Project-state, file manifest, test ledger and recovery patches. Gate: next task and actual evidence recorded. |

Phase 06/07 may be deferred without blocking a content-first v0.1.0 if requirements do not justify them. Historical native research sequence: OpenAI Codex, Claude Code, Google Antigravity, Cursor, GitHub Copilot, Gemini CLI, Windsurf, Cline and Roo Code where verifiable. Under ADR 0012 these are optional host-specific tracks; manual selection is the baseline. No host is currently represented as supported or tested.

## 3. Initial ten tasks (dependency ordered)

| ID | Priority | Task | Output / acceptance |
| --- | --- | --- | --- |
| T01 | P0 | Establish master operating contract | `docs/master-instruction.md` records roles, budget, safety, verification and delivery. |
| T02 | P0 | Establish charter, roadmap and project-state | Phase 01 baseline files contain scoped objectives, gate criteria and next action. |
| T03 | P0 | Research primary skill and interoperability standards | `research/standards.md` and `research/sources.yaml` with claim-level evidence for Agent Skills, AGENTS.md, MCP, JSON Schema, SemVer and SPDX. |
| T04 | P0 | Research host ecosystem and free-service constraints | `research/ecosystem-comparison.md` separates documented support, runtime tests, alternatives and unknowns; record terms/license caveats. |
| T05 | P0 | Construct extensible IT taxonomy | `registry/taxonomy.yaml` and domain documentation with stable IDs, clear boundaries and lifecycle coverage. |
| T06 | P0 | Gap analysis and catalog prioritization | `research/gap-analysis.md`, `registry/skill-catalog.yaml`, candidate backlog; twelve MVP entries or documented scope adjustment. |
| T07 | P0 | Write traceable requirements | PRD, SRS and requirement-to-test mapping; each MUST has observable acceptance. |
| T08 | P0 | Select architecture and threat controls | Architecture, ADRs and threat model; optional runtime features tied to requirements; legal/source evidence checked. |
| T09 | P0 | Specify canonical skill format | Skill template, metadata schema, valid/invalid examples and evaluation contract; verify against current standard. |
| T10 | P0 | Implement core policies and minimal repository foundation | Shared rules, workflows and safe bootstrap; only after T03–T09 gates. Then proceed to P11 and skill authoring. |

T01 and T02 are completed as handbook-derived artifacts; applying them to an actual repository remains unverified. T03 is the next eligible task.

## 4. Release sequence

1. `0.0.1-dev`: planning, research and architecture baseline, no public compatibility claim.
2. Internal content MVP: repository foundation, validated reference skill, bounded expansion, review evidence. Version determined from actual repository state.
3. v0.1.0 release candidate: validated release scope, security and licensing checks, reproducible install/use, accurate docs and known limitations.
4. v0.1.0 public release: only after release gate and explicit external publication authorization.
5. Subsequent patch/minor/major releases: evidence-backed SemVer decisions after actual compatibility impact analysis.

## 5. Personal-branding plan

Build credibility through one real reproducible demonstration, technical architecture notes, honest before/after evaluations where evidence exists, and contributor-friendly documentation. At a demonstrable MVP, prepare a four-week sequence: (1) problem and architecture, (2) reference skill and authoring process, (3) testing and observed limitations, (4) release/demo and contributor invitation. Use GitHub and LinkedIn without mandatory paid promotion. Avoid invented results, stars, users, customer claims and fabricated links. Measure reproducible demos, substantive feedback and resolved issues rather than vanity metrics. No content is published in Phase 01.

## 6. Revised qualification roadmap — R01–R10 (2026-12-16)

The original phase history remains intact. R01 changes the release claim scope, not the evidence or independent review standard. R02–R10 supersede the former native-only critical path for manual-content qualification; native evidence stays NOT RUN.

| ID | Work and exit criterion |
|---|---|
| R01 | Scope decision, requirements/traceability, protocol, CI reconciliation and regression guards; no promotion. |
| R02 | Deep content and reference review of all 12 skills in batches <=3; findings tied to sources, severity and actual evidence. |
| R03 | Analyze all 170 original cases, record actual outputs/assertions, failure conditions and unavailable evidence; reviewer-aware sessions labeled; independent grading separate. |
| R04 | Execute minimal synthetic target projects for applicable web/UI, API, data, backend and Flutter cases using available toolchains; record exact tests and gaps. |
| R05 | Defensive security/adversarial testing, permission boundaries, secret-safe fixtures; specialist review remains mandatory for high-risk acceptance. |
| R06 | Evaluate seven mandatory relationships and conditional edge; explicit manual composition scenarios and independently validated closure. |
| R07 | Improve concise guidance; measure actual bytes/lines and tokens only with known tokenizer; no unsupported agent latency/accuracy claim. |
| R08 | Resolve confirmed defects, preserve cases and IDs, rerun affected target/structural checks and independent review. |
| R09 | Source rights/NOTICE, supply chain, checksum manifest, reproducible recovery, safe approved scope packaging; no package while allowlist empty. |
| R10 | Independent gate review, explicit release decision, no unresolved high/critical defects; authorization before publication. |

See [R01 protocol](r01-qualification.md). R04 scoped executable evidence delivered; six partial and nine unavailable follow-up assertions carry forward. R05 scoped defensive qualification delivered; the corrected structural run was reconciled with macOS cancelled, so an exact-candidate three-platform pass remains pending. R06 maintainer-side manual composition scenarios delivered; independent validated closure remains 0/7 and HOLD. R07 maintainer guidance measurements and basic Markdown structure checks delivered; token and behavior measurements NOT RUN. R08 follow-up review reviewed 24 findings and fixed one confirmed test-harness defect while preserving all 12 IDs and 170 frozen cases; affected 79 tests and full 176 tests PASS locally; exact-candidate CI and independent review NOT RUN. A local multi-agent installer preview was delivered under ADR 0013 with local ownership, draft opt-in and no network or publishing; native discovery and release approval remain NOT RUN/HOLD. R09 release packaging/rights is next. Specialist review remains HOLD. No paid API or additional subscription. Existing free capacity may be used where available; no costs incurred or guaranteed quota. Do not start the other 62 skills before MVP quality work unless separately approved.
