# Phase 10 — Release preparation and recovery plan

P23–P24 from roadmap and FR-014–017/NFR-005; exact handbook wording unavailable. Current 0.0.1-dev; prospective v0.1.0 only. Formal G09/G10 HOLD. No release candidate, tag or distribution created.

## Distribution decision

Content-first distribution, with one canonical library. No Python wheels, native dependencies, global installer or mandatory model API bundled. A future release manifest must specify the exact approved commit, nonempty validated skill IDs and validated required dependency closure, relative file paths and SHA-256 checksums, source and license notices, compatible host/version scope and explicit omissions. The normal developer checkout is not an approved skill distribution. GitHub tag source ZIP/tar archives cover the tagged repository; a narrow custom asset does not prevent access to other tagged source files. Before tagging, independently review the whole tagged tree for rights, secrets and draft-content disclosure as well as the narrower approved distribution. Do not claim an unreviewed draft tree is a validated release. No archive creation while the allowlist is empty.

## Reproducible release steps (blocked)

1. Clear applicable G03–G09, source rights, security, native component notices and target tests. Freeze candidate commit and approve exact scope; no skill promotion by script.
2. From fresh trusted checkouts, rerun documented local validation and cross-platform CI; separately verify reviewed dependency hashes, manual selection/composition and lifecycle, actual applicable target checks and assisted case evidence. Native installs and behavior required only for a claimed integration (ADR 0012). Retain command, environment, log and revision. Review full file inventory, absence of secrets and ownership, and exclude tests/rubrics from distributable skill assets.
3. Stage only the approved skill packages and required relative resources, applicable policies, LICENSE, notices and documentation. Inspect exact bytes, reject unsafe paths/links/collisions, and construct deterministic archive metadata and sorted manifest; independently verify extraction into a disposable directory, hashes, required closure and actual target use. Record test results; do not publish while anything is missing. Archive tooling is deferred until scope is nonempty.
4. Prepare accurate versioned notes with explicit limits, verified host/version matrix, migration and known issues. Use SemVer; a prospective prerelease identifier does not waive quality requirements. Never overwrite released content under an existing version.
5. After recorded independent GO and explicit publication authorization, review intended GitHub tag/commit and assets, attach only approved files, and verify release checksums/attestation where available. Do not alter repository release settings without approval.

## Recovery and rollback

Retain exact previous approved commit and assets with manifest, hashes and validation evidence. There is no previous accepted release currently. Stop rollout on material defects; publish a correction/new version only after approval rather than moving an existing tag. Notify users accurately, distinguish local rollback from irreversible external effects, and use [manual lifecycle](phase08-lifecycle.md) to restore only owned unchanged files from verified backups. Preserve user edits, diagnostic evidence and applicable security reporting confidentiality. Re-run affected regressions and obtain a new release decision.

References: [SemVer 2.0.0](https://semver.org/), [GitHub release management](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository), [GitHub release archive behavior](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), [Apache license terms](https://www.apache.org/licenses/LICENSE-2.0). See [license/provenance ADR](adr/0004-license-and-provenance.md) and [qualification](phase09-qualification.md). No legal clearance or release guarantee implied.
