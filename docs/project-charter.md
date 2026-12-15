# Universal Agent Skills — Project charter

**Document status:** Phase 01 baseline, 15 December 2026  
**Proposed repository slug:** `universal-agent-skills`  
**Development version:** `0.0.1-dev`  
**Public release target:** `v0.1.0`  
**Budget:** ₹0 additional mandatory cash expenditure  
**Source plan:** AI Agent Skill Framework Prompt Handbook v2.0, P01–P02.

## 1. Problem and opportunity

AI coding agents can produce inconsistent outcomes because engineering practices, technology context, security boundaries, activation rules and verification expectations are dispersed across prompts and project-specific instructions. Repeating those instructions for every task wastes context and creates drift. Universal Agent Skills will offer reusable, narrowly scoped, independently reviewable skill packages that agents can discover or invoke through verified native mechanisms, with manual use as a fallback.

The project does not promise that all agents will autonomously apply skills correctly. The portable library provides guidance; host-controlled discovery, permissions and actual behavioral effectiveness require separate evidence.

## 2. Mission and audience

**Mission:** Make engineering guidance portable, actionable, secure, maintainable and testable across compatible AI coding workflows without requiring a paid platform.

Primary users: individual software engineers and maintainers using AI coding assistants. Secondary users: small development teams, open-source contributors and engineers evaluating reusable skill-based workflows. Initial examples focus on frontend, backend/API and Flutter/mobile engineering, then expand across the IT taxonomy as evidence and maintenance capacity permit.

**Value proposition:** One canonical, source-backed skill library with explicit activation/exclusion rules, progressively disclosed references, quality gates, test fixtures and transparent compatibility evidence. This positioning is a product hypothesis, not a verified competitor superiority claim.

## 3. Delivery scope

### v0.1.0 — content-first MVP

- Canonical skill format, shared engineering policies, stable IDs and a searchable catalog.
- Twelve candidate MVP skills, subject to Phase 02 prioritization and scope review. The first reference skill is `frontend-accessibility`.
- Local structural validation, dependency consistency checks and a repeatable authoring/review workflow.
- Installation or manual-use instructions and evidence-level compatibility matrix. A host-specific adapter is included only if verified and needed.
- Source and license attribution, example tasks, evaluation fixtures, security boundaries, contributor documentation and release evidence.

Proposed starting candidates: `frontend-accessibility`, `task-planning`, `code-review`, `debugging`, `test-design`, `secure-coding`, `git-safe-workflow`, `frontend-engineering`, `api-design`, `backend-engineering`, `database-design`, `flutter-engineering`. These are planning labels, not implemented skills; P04/P05 will resolve overlapping boundaries, canonical IDs and dependencies before authoring.

### Optional expansion after proven need

Local project context detection; deterministic skill selection and composition; workflow planning and policy checks; host adapters; installer/CLI and version management. Each optional feature needs a requirement, ADR, tests and independent release gate. The content library must remain usable without it.

### Non-goals

No hosted SaaS, mandatory model API, custom model training, autonomous permission escalation, automatic execution of third-party skill scripts, guarantee of universal host compatibility, duplication of all vendor-specific guidance, or attempt to cover every technology in the first release. No arbitrary skill-count target as proof of industry coverage. No publication, deployment, package registration or GitHub remote changes as part of this phase.

## 4. Architecture option comparison

| Option | Portability and adoption | Maintenance and evaluation cost | Security exposure | Decision |
| --- | --- | --- | --- | --- |
| Portable skills only | High potential; manual use remains possible | Lowest; evaluate content and host behavior separately | Lowest runtime attack surface; prompt injection still matters | Start here |
| Skills plus local CLI/validator | Useful reproducible discovery/validation; requires local tooling | Moderate; test parsing, paths and platform behavior | Filesystem and dependency risks | Add minimal validator if justified by Phase 03 |
| Full orchestration/runtime | Potential richer selection/workflows; host differences remain | Highest; more integration, regression and behavioral evaluation | Permission, execution, context and supply-chain risks | Defer until documented need |

Select content-first development with the smallest justified validator. Preserve canonical content independently from tooling. Proposed TypeScript/Node.js LTS/pnpm/JSON Schema and Apache-2.0 decisions must be verified and recorded in Phase 03 ADRs; no current version or license compliance is asserted here.

## 5. Zero-additional-cash policy

Use existing computing resources, local files, Git and freely available tools. Existing internet/electricity/hardware and any separately owned agent subscription are not funded by the framework. Free-tier allowances and licenses are not guaranteed indefinitely. The core must not depend on any quota-limited cloud service.

| Potential dependency | Default | Fallback |
| --- | --- | --- |
| GitHub repository/CI | Optional public repository and CI after terms are checked | Local Git and local test commands |
| Host coding agent | Use already accessible hosts where permitted | Manual portable skill reading; host behavior NOT RUN |
| Documentation hosting | Repository Markdown | Local Markdown |
| Registry and validation | Local tooling, no mandatory remote API | Canonical files and local inspection; no unsupported claims |
| Behavioral evaluation | Available local/authorized host runs | Offline fixtures and explicit NOT RUN status for unavailable host tests |

Phase 02 verifies current free-service terms and relevant tool/standard licenses before any dependency is adopted. No payment or subscription is authorized by this charter.

## 6. Proposed success measures and release gates

| Measure | Target for initial release |
| --- | --- |
| Catalog integrity | 100% of released IDs unique; all required references resolve; zero mandatory dependency cycles |
| Skill quality | Every released skill meets the template definition of done and has traceable source records, activation/exclusion, safety and concrete outcomes |
| Structural validation | All applicable required schema, registry and regression checks pass |
| Evaluation | Positive, negative, ambiguous, multi-skill, missing-context and version-mismatch cases are defined for each applicable skill; actual results and unexecuted checks are reported separately |
| Security | Zero unresolved critical/high security or correctness findings in release scope; no silent unauthorized execution or secret collection |
| Compatibility | Documented, installation-tested and behavior-tested claims recorded separately per host/version; no unsupported compatibility assertions |
| Reproducibility | Fresh checkout can reproduce mandatory local checks with documented tooling and no required paid services |
| Adoption | At least one reproducible demonstration, a contributor path and a feedback channel at launch; no guaranteed stars, downloads, users or revenue |

These are acceptance targets, not measured results. Numerical routing precision/recall or agent outcome-improvement thresholds are deferred until Phase 02/03 defines representative fixtures and a baseline.

## 7. Governance and decision rights

A solo maintainer owns scope and public release decisions. The implementation agent makes routine reversible technical decisions, documents rationale, and works in bounded batches. An independent reviewer evaluates evidence rather than relying on implementer assertions. Actual execution is conditional on repository and tool access. Destructive modifications, remote publishing, account changes, new spending and external transmission of private data require authorization. Preserve existing repository history, work and configuration.

## 8. Risks and mitigations

| Risk | Severity | Mitigation |
| --- | --- | --- |
| Host behavior varies or changes | High | Verify official docs, record host version and actual evidence, preserve manual fallback |
| Prompt injection or untrusted scripts | High | Treat third-party content as data; no automatic script execution; least privilege; threat-model tests |
| Overbroad taxonomy leads to unmaintained content | High | Prioritized MVP; bounded batches; stable maturity labels; defer nonessential features |
| Outdated or unsupported technical claims | High | Claim-level source records and periodic review; mark unverified claims |
| Licensing/redistribution conflicts | High | Verify upstream license, attribution and reuse permissions before redistribution |
| Unavailable host/model evaluation | Medium | Keep behavioral checks NOT RUN; narrow claims and release scope |
| Free-tier changes | Medium | Local fallback; no mandatory external paid dependency |
| Context/output limits | Medium | Complete-file batches, durable handoff, recovery protocol |
| Unverified repository path or existing work | Medium | Discover actual workspace/remote before writing; preserve user changes |

## 9. Phase 01 acceptance

The charter establishes problem, personas, value hypothesis, scope, non-goals, budget policy, option decision, measurable acceptance targets, governance and risks. The accompanying roadmap and project-state ledger establish dependency order and next work. Phase 01 does not require implementation, remote publication or claims about current standards/host versions. Those are deferred to the appropriate research and validation gates.
