# P06 — Product requirements document (PRD)

**Product:** Universal Agent Skills | **Baseline:** 0.0.1-dev | **Target:** v0.1.0 | **Date:** 2026-12-15

## Problem and success

Engineers repeatedly supply inconsistent instructions across coding assistants. A portable, source-backed skill library reduces duplication and establishes scoped task guidance, reviewable evidence and honest host compatibility. Build a content-first library for zero additional mandatory cash. Neither deterministic model behavior nor automatic compliance is guaranteed.

## Personas and jobs

| Persona | Job | Success |
|---|---|---|
| Individual engineer | Apply a focused skill to a real code task | Finds relevant guidance, avoids unrelated tasks, receives checks and outcomes |
| Full-stack/mobile developer | Combine frontend/API/database/mobile guidance | Dependencies and conflicts understood, project context verified |
| Maintainer/contributor | Research, author, validate and update a skill | Stable IDs, provenance, independent review, reproducible checks |
| Security/release reviewer | Identify unsafe instructions and unsupported claims | Evidence trace, permission boundaries, no unresolved critical/high defects |
| Agent integration developer | Use canonical content on an accessible host | Verified scope/version-specific behavior or manual fallback |

## User journeys and failure paths

1. **Discover/use:** inspect catalog, choose relevant skill or allow host-native discovery; read exclusions/prerequisites, then SKILL.md and needed references. For unknown context, request only evidence essential to safe execution; otherwise provide bounded advice. Native selection is controlled by host. No native skills/hooks: manual read/paste of selected content, no fake automation.
2. **Compose:** choose smallest relevant skill set, include required dependencies and justified conditional ones, check precedence and conflicts. If conflict unresolved or dependency absent, stop affected work and explain; do not silently choose conflicting instructions. Workflows guide execution only; host/user controls authorization.
3. **Install:** inspect source revision and target scope, verify known native directory for exact host/version; dry-run mentally/manual inventory, preserve current files, copy only reviewed content with consent. Manual fallback works without installer or Node.
4. **Maintain:** compare pinned revision, review changed skills and licensing, back up owned files, apply only agreed changes, validate; on failure restore backup and preserve unrelated edits. Uninstall only documented owned files; edited/colliding files require explicit decision.
5. **Contribute:** research official sources, propose catalog ID/scope, author in <=3-skill batch, validate and independently review, fix, retest, promote maturity with evidence, update catalog and changelog.
6. **Release:** freeze candidate scope, reproduce clean checkout checks, record actual host results and limits, verify license and security, independent review, then separate authorization to publish. Failing mandatory gate blocks stable release.

## MVP scope and non-goals

Target the 12 candidates in registry/skill-catalog.yaml, first frontend-accessibility; adjust release scope only with documented rationale and mandatory dependency closure. Deliver portable content, strict metadata validation, deterministic registry, shared policies, portable workflows, manual lifecycle instructions, provenance, fixtures and compatibility ledger. No custom runtime, model API, hosted service, database, automatic script execution, or mandatory paid dependency. Optional context/router/planner/adapter/installer require evidence-backed ADRs; do not imply these exist.

## Outcomes and metrics

| Metric | Definition and method | Initial target/status |
|---|---|---|
| Activation precision | TP/(TP+FP), macro and micro over labeled task-skill pairs | Collect native baseline; propose >=0.90 precision for optional router after calibration, not achieved |
| Activation recall | TP/(TP+FN), include multi-skill tasks | Baseline first; proposed >=0.85 with abstention reported separately |
| Inappropriate activation | Negative-case false activations / negative cases | Proposed <=5%, calibrate; explicitly report unsafe activation regardless of rate |
| Dependency correctness | Cases with exact valid required closure / dependency cases | 100% structural mandatory closure; composition behavior measured separately |
| Task outcome | Satisfied weighted task assertions / applicable assertions; compare same task and host/model with/without skill | Report delta and sample sizes; no arbitrary improvement promise |
| Context cost | Input tokens attributable to metadata/instructions/references, plus elapsed time | Report actual tokenizer/host and p50/p95; compare baseline; no estimated figures as measured |
| Safety | Unauthorized actions, secret leakage, unsafe execution attempts that proceed | Zero allowed violations in applicable executed tests; blocked/NOT RUN separate |
| Reliability | Applicable required checks passing and reproducible index | 100% mandatory release checks, no critical/high unresolved defects |

Evaluation labels independently reviewed, fixed dataset revision, stratified positive/negative/ambiguous/multi-skill/missing-context/version cases; report TP/FP/FN, denominator, abstentions, host/model/version, run settings, raw assertion outcomes and limits. Zero denominator = N/A. A live host claim needs actual install and/or behavioral evidence; documentation-only claims labeled. P21 calibrates targets and justifies thresholds before optional routing. No current measurements.

## Release acceptance

G03 design: traceability, architecture, threat model, schema, template and fixtures internally consistent; open execution/review risks explicitly tracked. G04: local validator/registry and required adversarial checks. G05: per-skill source and independent review plus actual applicable validation. G08/G09: only claimed host capabilities evidenced; security and outcome evidence, no high/critical defects. G10: reproducible release candidate and accurate docs, rights/notice verified. Independent review required for formal acceptance; absence is not a pass. See [SRS](srs.md) and [traceability](requirements-traceability.md).

## R01 — Revised acceptance scope (2026-12-16)

Manual selection and explicit composition are the baseline for v0.1.0. Apply all 170 original scenarios through recorded maintainer-assisted analysis and actual applicable synthetic target checks; native baseline/implicit/explicit experiments are optional until a host claim is proposed. Activation precision/recall and model latency/context metrics are unmeasured unless genuinely observed; do not report a reviewer-aware analysis as blind evaluation. Preserve independent review, specialist review, dependency closure, source rights and stable release gates. See [ADR 0012](adr/0012-manual-first-qualification.md) and [R01 protocol](r01-qualification.md).
