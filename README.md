# Universal Agent Skills

A content-first, vendor-neutral AI agent skill library for software engineering and IT. Current status: **0.0.1-dev development candidate**; 74 catalog entries (62 planned, 12 drafts), 12 MVP candidates, no validated skills or certified host compatibility.

Read [charter](docs/project-charter.md), [roadmap](docs/roadmap.md), [catalog](docs/skill-catalog.md), [skill specification](docs/skill-specification.md), [architecture](docs/architecture.md) and [current state](docs/project-state.md). Native/manual skill consumption is portable Markdown and does not require Python. The local validator reads bounded canonical files; opt-in context and selection diagnostics do not read task-project file contents, run skills or grant permissions. Separate dependency qualification probes use public metadata and isolated downloads only when explicitly run.

## Local contributor tooling

Python 3.13, Git and an isolated environment. From a trusted checkout:

```sh
python -m venv .venv
# Activate using the shell-appropriate command, then:
python -m pip install --only-binary=:all: --no-deps --require-hashes -r requirements.verified-wheels.lock
python -m pip check
python -m tools.check_style
python -m tools.uas validate
python -m unittest discover -s tests/phase04 -p "test_*.py" -v
python -m tools.uas generate-registry
python -m tools.uas check-registry
```

macOS/Linux activation: `source .venv/bin/activate`. Windows PowerShell: `.\.venv\Scripts\Activate.ps1` or use the environment interpreter directly without activation. Offline dependency installation needs a previously verified wheelhouse (`--no-index --find-links /path/to/wheels`); no network during validation. Exact version pins are provided in requirements.lock. The hash-enforced installation above supports the observed wheel variants only; other variants require separate qualification and must not silently fall back. Observed wheel hashes and hash-enforced offline installation passed for the recorded Linux x86_64, Windows AMD64 and macOS ARM64 selections; see the [qualification report](docs/phase09-qualification.md). Independent provenance, licensing and other platform selections remain unqualified. See [developer checks](docs/developer-checks.md).

The checked-in registry contains all twelve MVP draft canonical skills: [api-design](skills/api-design/SKILL.md), [backend-engineering](skills/backend-engineering/SKILL.md), [code-review](skills/code-review/SKILL.md), [database-design](skills/database-design/SKILL.md), [debugging](skills/debugging/SKILL.md), [flutter-engineering](skills/flutter-engineering/SKILL.md), [frontend-accessibility](skills/frontend-accessibility/SKILL.md), [frontend-engineering](skills/frontend-engineering/SKILL.md), [git-safe-workflow](skills/git-safe-workflow/SKILL.md), [secure-coding](skills/secure-coding/SKILL.md), [task-planning](skills/task-planning/SKILL.md), [test-design](skills/test-design/SKILL.md). None is release-accepted; required dependencies remain unvalidated. To see an isolated example, read [fixture-review](tests/fixtures/skills/valid/fixture-review/SKILL.md); it is not a released skill. Use [shared policies](core/policies/README.md) and [workflows](workflows/README.md) proportionately. See [security](SECURITY.md) and [contributing](CONTRIBUTING.md). Intended license Apache-2.0 for original project material; third-party rights and dependency clearance remain subject to review.

## Local multi-agent installer preview

See the [installer guide](docs/installer.md), [upstream research](docs/installer-research.md) and [ADR 0013](docs/adr/0013-local-multi-agent-installer.md). From a trusted checkout, `python -m tools.uas list-agents` lists adapters and `python -m tools.uas install --agent claude --skill api-design --include-drafts` installs a skill projection for preview evaluation. All 12 skills remain drafts, so `--include-drafts` is required. The installer is local and offline, copies only `SKILL.md` and `references/`, records per-file ownership in `.uas/install-state.json`, and supports update, uninstall, dry-run and rollback. No package, publication, native compatibility claim or release approval is added; release remains **NO-GO**.

## Optional Phase 06 diagnostics

See [context marker probe and explicit selection preflight](docs/phase06-diagnostics.md). No automatic router; native/manual discovery remains default. These are contributor diagnostics only, not validated host behavior.

## Phase 08 compatibility and lifecycle

See [host evidence](docs/phase08-compatibility.md) and [manual lifecycle](docs/phase08-lifecycle.md). No host is certified; all 12 skills remain drafts. Use the isolated educational fixture only for disposable compatibility tests, not a production install.

## Phase 09 security and evaluation

See [internal QA report](docs/phase09-verification.md) and [behavioral evaluation protocol](docs/phase09-evaluation.md). Structural tests do not establish host effectiveness or release security. All canonical skills remain drafts.

## Start here and release status

See [quickstart](docs/quickstart.md), [troubleshooting](docs/troubleshooting.md), [release checklist](docs/release-checklist.md), [public release contract draft](docs/public-release-contract.md), [public release evidence plan draft](docs/public-release-evidence-plan.md) and [release plan](docs/phase10-release-plan.md). The contract and [scope record](docs/public-release-scope.json) are drafts: the approved public scope is empty and no packaging or publication is authorized. The evidence plan starts with the seven unvalidated required dependency edges. The [R06-E05 reviewer handoff draft](docs/reviewer-handoff-r06-e05.md) holds the local structural preflight record, and the [R06-E05 target-check and guidance-use plan](docs/release-evidence/R06-E05/evidence-plan.md) holds the plan. A [safe local collection pass](docs/release-evidence/R06-E05/collection-record-2026-12-21.md) recorded exact candidate hashes, missing engine toolchains and one supplemental SQLite target pass. The planned T02-T04 fixtures now exist in `tests/r06_e05/` and their SHA-256 values are recorded in the target records. T02 ran as a supplemental SQLite check only (`PASS - SUPPLEMENTAL SQLITE TARGET CHECK ONLY`); T03/T04 mandatory engine checks, guidance-use and independent review remain NOT RUN and the edge remains NOT VALIDATED. Release decision **NO-GO**: 12 drafts, zero validated skills, zero certified hosts, 0/170 live behavioral cases, 0/7 accepted required relationships. No v0.1.0 release or release candidate has been approved.

## Maintenance and development demonstration

See [maintenance guidance](docs/maintenance.md) and the [reproducible structural demonstration](docs/phase11-demo.md). Native behavior and formal release acceptance remain unverified. [Launch planning](docs/phase11-launch.md) contains drafts only; no public launch is authorized.

## Continuity and qualification

See [recovery and handoff](docs/phase12-continuity.md) and [test ledger](docs/phase12-test-ledger.md). Upstream reference format validation passed 12/12 at the historical recovery candidate. Native behavior remains unverified; formal release acceptance remains blocked.

## Revised qualification scope

[ADR 0012](docs/adr/0012-manual-first-qualification.md) makes manually selected portable guidance the release target. [R01 protocol](docs/r01-qualification.md) defines actual assisted analyses and synthetic target tests, with native integration evidence optional unless claimed. Independent review, security, rights and validated dependency closure remain mandatory. No native agents or paid API required; current release NO-GO.

[R02 maintainer review](docs/r02-review.md) covers all 12 draft skills and relevant references. It is not independent acceptance; the original cases remain unexecuted.

[R03 assisted scenario evidence](docs/r03-verification.md) records all 170 original prompts with actual maintainer-authored responses and missing-evidence dispositions. This is not independent or executed target qualification. Stable release remains NO-GO.

[R04 executable synthetic engineering evidence](docs/r04-verification.md) records real database, HTTP, browser, Node, JWT, debugging and Git checks. Original application and independent qualification remain open; no native compatibility claim.

[R05 defensive security qualification](docs/r05-verification.md) records scoped runtime checks, corrected validator/advisory defects and hash-enforced CI. The corrected structural run was reconciled with the macOS job cancelled; a three-platform pass remains pending and independent specialist review remains required.

[R06 manual dependency composition](docs/r06-verification.md) records maintainer-side preflight scenarios for all seven required edges and the conditional edge. Independent validated closure remains 0/7 and HOLD.

[R07 guidance measurements](docs/r07-verification.md) records actual bytes, lines and basic Markdown structure checks for 53 skill files. Token counts and agent behavior are NOT RUN; release remains NO-GO.

[R08 follow-up review](docs/r08-verification.md) records review of 24 findings, correction of one confirmed test-harness defect and affected local checks. No skill or frozen-case changes were made; exact-candidate CI and independent review are NOT RUN; release remains NO-GO.

## R09 candidate packaging

[R09 packaging tooling](docs/r09-packaging.md) and the [R09 record](docs/r09-packaging.json) add a deterministic candidate archive builder and verifier for the exact 12-skill candidate scope. Candidate builds require `--include-drafts`, label the archive **QUALIFICATION CANDIDATE - NOT A RELEASE**, include only agent-facing guidance plus LICENSE, NOTICE, a candidate notice, manifest and checksums, and never overwrite existing output. Release packaging is blocked by the empty approved scope and NO-GO decision. No archive is committed and no publication occurs. All 12 skills remain drafts; G-PKG, exact-candidate CI and independent review remain NOT RUN. Exact inputs still needed for independent review, PostgreSQL/MySQL target checks and guidance-use are listed in [inputs-needed.md](docs/release-evidence/R06-E05/inputs-needed.md).
