# Public release contract — draft for approval

Status: **DRAFT — NOT APPROVED OR ADOPTED**. Release decision: **NO-GO**. Current version: `0.0.1-dev`. Target stable version: `0.1.0`. Date: 2026-12-19.

This document is a proposed project policy and public commitment for a future stable release. It does not approve a release scope, promote a skill, package an artifact or authorize publication. The machine-readable scope record is [public-release-scope.json](public-release-scope.json). The staged gate evidence plan is [public-release-evidence-plan.md](public-release-evidence-plan.md), with a [machine-readable plan](public-release-evidence-plan.json). It starts with the seven unvalidated required dependency edges. Release gates remain in [release readiness](r01-release-readiness.json) and [release checklist](release-checklist.md). Installer behavior is described in [installer.md](installer.md) and [ADR 0013](adr/0013-local-multi-agent-installer.md).

## 1. Approved public scope now

The approved public scope is **empty**:

| Item | Approved now |
|---|---|
| Publication authorized | `false` |
| Release channel | `NONE` |
| Approved release skill IDs | `[]` |
| Approved public agents | `[]` |
| Approved public platforms | `[]` |
| Public preview approved | `false` |
| Package, archive or tag | `NOT BUILT / NOT CREATED` |

All 12 canonical skills remain `draft`. Independent skill reviews are 0/12. Validated required dependency edges are 0/7. Certified hosts are 0/9. Native agent discovery is `NOT RUN`. Packaging and publication are `NOT RUN` or `HOLD`. Local checks do not replace exact-candidate CI, independent review or owner approval.

The local installer under ADR 0013 is an opt-in preview tool, not a public release or public support commitment. `--include-drafts` is a local evaluation option only. No public preview channel is approved.

## 2. Proposed candidate scope for v0.1.0

This scope is **proposed only**. No item enters the approved scope automatically. The owner must approve an explicit, nonempty allowlist after the gates in section 3 pass.

### Skills

The candidate set is all 12 MVP skill IDs:

`api-design`, `backend-engineering`, `code-review`, `database-design`, `debugging`, `flutter-engineering`, `frontend-accessibility`, `frontend-engineering`, `git-safe-workflow`, `secure-coding`, `task-planning`, `test-design`.

Each skill must be validated and independently accepted before admission. Every included skill must carry its required dependency closure. All seven required dependency edges and the one conditional edge must be validated. A first release may approve a smaller explicit subset, but it must not infer scope from the registry or include unvalidated dependencies.

### Platforms and runtime

Public support candidates are limited to these exact targets:

| OS | Architecture | Python | State |
|---|---|---|---|
| Linux | x86_64 | 3.13.x | QUALIFICATION TARGET |
| macOS | arm64 (Apple silicon) | 3.13.x | QUALIFICATION TARGET |
| Windows | x86_64 / AMD64 | 3.13.x | QUALIFICATION TARGET |

Each target must pass exact-candidate CI and artifact checks. The public installer target is CPython 3.13.x. No support claim is made for other Python versions, operating systems, architectures or wheel variants. Skills remain portable Markdown and do not require Python to use.

### Agents

The proposed public support set is the four adapters with documented locations:

- `universal` (shared `.agents/skills` root)
- `codex`
- `claude`
- `copilot`

Native discovery and behavior must pass for each claimed agent. The other five adapters (`antigravity`, `cursor`, `gemini`, `windsurf`, `opencode`) remain **experimental**. They stay outside public support claims until their documentation, discovery paths, current product behavior and tests are verified. No agent is certified today.

### Release path and channels

This draft selects a **stable-only** first release. It does not authorize a public prerelease or preview. After separate approval, the first public channel is a versioned, immutable release artifact from the approved repository release page. Package registries, marketplaces, branch installs, remote update endpoints and automatic updates are not approved. Channel selection, publisher identity and signing identity need explicit owner approval.

## 3. Admission gates

A gate passes only with recorded evidence for the exact candidate revision and approved scope. Missing evidence blocks release. A local or scoped pass does not satisfy a whole requirement.

| Gate | Requirement | Current state |
|---|---|---|
| Owner approval | Explicit approval of skill IDs, agents, platforms, channel and publication | NOT RECORDED / HOLD |
| Independent review | 12/12 independent skill reviews and applicable lifecycle review | 0/12 / HOLD |
| Security | Specialist secure-coding review; no unresolved high or critical finding | NOT RUN / HOLD |
| Behavior evidence | Applicable actual target checks and independent acceptance of 170 cases | HOLD |
| Dependency closure | 7/7 required edges validated, including the conditional edge rule | 0/7 / HOLD |
| Rights and notices | Source rights, LICENSE, NOTICE and third-party notices cleared | HOLD |
| Supply chain | Reviewed dependency closure, hashes, wheels and artifact provenance | HOLD |
| Exact-candidate CI | All approved platforms PASS on the exact candidate | NOT RUN |
| Native discovery | Each claimed agent and platform verified; no untested public claim | NOT RUN |
| Packaging | Reproducible archive, manifest, checksums, signature and extraction test | NOT RUN |
| Publication | Separate explicit authorization after all other gates | HOLD |

Current limits include the R05 corrected structural run with a cancelled macOS job, R06–R08 and installer CI not run, and R07 token and behavior measurements not run. See [release checklist](release-checklist.md) for evidence links.

## 4. Contract commitments after approval

A public stable release under this contract must meet these terms:

1. **Truthful scope.** The release includes only skill IDs, agents, platforms and files listed in the approved scope record. It never includes drafts, unapproved references, tests, rubrics or hidden extras.
2. **User control.** Install, update and remove actions need an explicit user command. Public tooling supports dry-run, a local ownership manifest, conflict protection, preservation of user edits and unrelated files, and rollback. It validates source and artifact integrity before writing.
3. **Local and private by default.** Public skills and installer tooling do not send telemetry, collect task content, start background network calls or update themselves remotely. Skills do not grant tool permissions, run commands or expand host authority.
4. **Integrity.** Each artifact is immutable and versioned. It includes a complete file manifest with SHA-256 hashes, an SBOM or dependency inventory where applicable, reproducible build records, checksums and an approved signing or attestation method where available.
5. **Security.** Security reports use [SECURITY.md](../SECURITY.md). Confirmed high or critical issues block release or trigger a documented stop, correction and notice process. Secrets, private data and unreviewed binaries do not enter a release.
6. **Rights and license.** The distributed artifact includes the repository Apache-2.0 [LICENSE](../LICENSE), [NOTICE](../NOTICE) and all required third-party notices. The current NOTICE says notices and dependency rights must be verified before release; that review is still HOLD.
7. **Versions.** Artifacts use SemVer 2.0.0. Skill IDs are stable and never reused. Skill metadata uses SemVer core versions. Released bytes and versions are never overwritten.
8. **Compatibility and changes.** Breaking changes to skill behavior, IDs, metadata, installer state or agent layout need a new major version or a documented compatibility path. Release notes list changed skills, known limits, exact tested agent versions, migrations and security fixes.
9. **Update and removal.** Updates are explicit actions against an immutable approved version. The tool verifies integrity, checks shared-root ownership, preserves modified files and rolls back on failure. Removing one agent or skill does not delete files owned by other agents or the user.
10. **Deprecation.** Deprecated skills keep their ID, state the reason and name a replacement where one exists. Removal is not silent. Prior approved artifacts remain available while supported, subject to security and legal limits.
11. **Support.** Public support covers only the approved matrix. Community support is best effort and gives no service-level guarantee or warranty beyond the Apache-2.0 license. Known defects and limitations are published in release notes.
12. **Contract changes.** A published release follows the contract approved for it. Material changes apply to a later version after owner approval and recorded review. The scope record and release evidence must match the published artifact.

## 5. Approval record

No approval is recorded. The following roles are pending:

| Role | Decision | Date | Evidence |
|---|---|---|---|
| Project owner | NOT RECORDED | — | — |
| Independent reviewer | NOT RECORDED | — | — |
| Security specialist | NOT RECORDED | — | — |
| Rights and notices reviewer | NOT RECORDED | — | — |
| Release manager | NOT RECORDED | — | — |

On approval, update [public-release-scope.json](public-release-scope.json) with the approved skill IDs, agents, platforms, channel, version, artifact location, hashes, approver, date and evidence links. Until then, `publication_authorized` stays `false`, the approved lists stay empty and the decision stays `NO-GO`.

## 6. Not implemented by this draft

This draft creates no package format, build script, archive, wheel, bundle, signature, SBOM, tag, GitHub Release, registry entry, publisher account, deployment, announcement or remote endpoint. It does not change skill content, metadata, maturity, dependency graph, frozen cases or license files. Packaging and publishing remain not started.
