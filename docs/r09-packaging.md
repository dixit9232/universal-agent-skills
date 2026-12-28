# R09 candidate packaging

Status: **CANDIDATE PACKAGING TOOLING IMPLEMENTED — RELEASE PACKAGING NOT RUN**. Release decision: **NO-GO**. Date: 2026-12-28.

This work prepares packaging for the 12-skill candidate scope. It does not publish anything, does not build an approved release artifact and does not change skill maturity. All 12 skills remain **draft**. The approved public release scope remains empty and `publication_authorized` remains `false`.

The machine-readable record is [r09-packaging.json](r09-packaging.json). Release gates are in [public-release-scope.json](public-release-scope.json), [public-release-contract.md](public-release-contract.md), [public-release-evidence-plan.md](public-release-evidence-plan.md) and [release-checklist.md](release-checklist.md). Exact missing inputs for the first edge are in [inputs-needed.md](release-evidence/R06-E05/inputs-needed.md).

## 1. What was added

- `tools/packaging.py` builds and verifies deterministic **qualification candidate** archives.
- `python -m tools.packaging ...` exposes the same commands through the local CLI.
- `tests/phase04/test_r09_packaging.py` checks scope integrity, draft guards, release refusal, deterministic bytes, manifest and checksums, clean extraction, tamper rejection and documentation.
- No generated archive is committed. The 12-skill candidate archive is built locally in ignored `dist/`; temporary build output is also allowed.

Commands from the repository root:

```sh
mkdir -p dist
python -m tools.packaging build-candidate --output dist/universal-agent-skills-0.0.1-dev-candidate.tar.gz --include-drafts
python -m tools.packaging verify --archive dist/universal-agent-skills-0.0.1-dev-candidate.tar.gz
python -m tools.packaging verify --archive dist/universal-agent-skills-0.0.1-dev-candidate.tar.gz --extract /tmp/uas-candidate-extract
python -m tools.packaging build-release --output dist/release.tar.gz
```

The last command is intentionally blocked. It fails with `E_RELEASE` because the approved release scope is empty and the release decision is `NO-GO`.

## 2. Candidate archive contents

The candidate archive is labelled **QUALIFICATION CANDIDATE - NOT A RELEASE**. It contains:

- `skills/<id>/SKILL.md` and `skills/<id>/references/**` for all 12 candidate skills, in dependency order.
- `LICENSE`, `NOTICE` and `CANDIDATE-NOTICE.txt`.
- `PACKAGE-MANIFEST.json` with scope, skill versions, maturity, dependency order, sorted file sizes and SHA-256 values, exclusions and limits.
- `SHA256SUMS` covering every payload file plus the manifest.

It excludes `skill.yaml`, `tests/`, `cases.json`, evaluation fixtures, rubrics, controller records, review records, installer state and runtime tools. It makes no network request and performs no package-manager, tag, registry or publication action.

The archive is deterministic: sorted file entries, fixed mode `0644`, `mtime` 0, `uid`/`gid` 0, empty owner names and gzip `mtime` 0. Building twice from the same inputs gives identical bytes and SHA-256. The tool refuses to overwrite an existing output.

## 3. Guards

- Candidate build requires `candidate_scope.skill_ids` to match the canonical registry exactly (12 skills today).
- Candidate build requires `--include-drafts` while draft skills are included.
- The manifest always records `release_ready: false`, `published: false`, `signed: false` and all draft maturity values.
- Verification rejects malformed archives, non-regular or linked entries, path traversal, duplicate or case-colliding paths, non-deterministic metadata, unsorted entries, missing files, checksum mismatches, unexpected paths and release-claiming manifests.
- Clean extraction is allowed only into a missing or empty destination. Extraction verifies the whole archive before writing.
- Release packaging checks the approved scope, decision, skill maturity and dependency closure, then still refuses because release packaging is not implemented in candidate tooling.

## 4. Local verification

Local checks used the isolated Python 3.12.3 `.venv` restored from `requirements.lock`. Observed results: R09 packaging tests 7 PASS; targeted contract/state/document/packaging modules 27 PASS; full suite 213 PASS; style and syntax for 42 Python files PASS; compile, validation (12 skills, 0 warnings), registry check and `git diff --check` PASS. A temporary CLI candidate archive built with exit 0 and verified with exit 0: 58 files, 12 skills, 63,727 bytes; the temporary directory was removed and no archive was committed.

The 12-skill candidate archive was built locally on 2026-12-28 at `dist/universal-agent-skills-0.0.1-dev-candidate.tar.gz`: 63,727 bytes, SHA-256 `459260e9535a58c165890ad39dfa86a33fde81441735075ece41b9618a26bd66`. Verification returned exit 0: `PASS: candidate package verified: 58 files, 12 skills`. The archive contains `PACKAGE-MANIFEST.json`, `SHA256SUMS` (57 lines covering the manifest and all payload files) and `CANDIDATE-NOTICE.txt`; the manifest label is `QUALIFICATION CANDIDATE - NOT A RELEASE`, `release_ready=false`, and all 12 skills are `draft`. The release guard command `.venv/bin/python -m tools.packaging build-release --output dist/release.tar.gz` exited 1 with `E_RELEASE: Approved release scope is empty; release packaging is blocked` and wrote no release file. The candidate archive is ignored by Git, is not committed and is not a release.

These checks are **local structural candidate packaging checks only**. They are not exact-candidate cross-platform CI, not independent artifact verification and not release acceptance. `G-PKG` remains **NOT RUN** (0/12 independent skill reviews, 0/7 validated required edges) and the release decision remains **NO-GO**.

## 5. Still required outside this tooling

R09 release packaging and artifact verification cannot pass without a nonempty owner-approved scope, 12/12 independent skill reviews, independent security and rights/supply-chain clearance, 7/7 validated required edges, applicable target and guidance-use evidence, exact-candidate CI on the approved platforms, native discovery for claimed agents and independent clean-extraction verification. The local candidate archive in ignored `dist/` is not release approval or evidence for any dependency edge. The exact inputs for independent review, PostgreSQL/MySQL target checks and guidance-use are listed in [inputs-needed.md](release-evidence/R06-E05/inputs-needed.md).
