# Public release gate evidence plan — draft

Status: **DRAFT — NOT APPROVED OR EXECUTED**. Release decision: **NO-GO**. Date: 2026-12-19. Current version: `0.0.1-dev`; target: `0.1.0`.

This plan defines the evidence needed to pass the gates in the [public release contract](public-release-contract.md). It starts with the seven required dependency edges. It does not collect new approval evidence, implement packaging or authorize publication. The [scope record](public-release-scope.json) keeps the approved public scope empty. The machine-readable plan is [public-release-evidence-plan.json](public-release-evidence-plan.json).

## 1. Current position

- All 12 skills are `draft`; independent skill reviews are **0/12**.
- Required dependency edges validated independently: **0/7**. One conditional edge remains unvalidated.
- Behavior: all 170 cases have maintainer-assisted responses, but 30 are partial and 35 assertions are NOT RUN. R04 has 20 scoped target demonstrations, 6 partial and 9 unavailable follow-ups. Independent acceptance is missing.
- Security specialist review: **NOT RUN**. Native agent discovery: **NOT RUN**. Packaging: **NOT RUN**. Publication: **HOLD**.
- The corrected R05 structural CI run had a cancelled macOS job. A fresh exact-candidate three-platform pass is pending.
- Rights/NOTICE clearance and supply-chain provenance remain **HOLD**.

Maintainer scenarios from [R06](r06-verification.md) are useful planning inputs. They are not independent validation. See [r06-composition.json](r06-composition.json).

## 2. Evidence rules

Every evidence record must name the exact candidate revision and must be attributable to a person or role. Use these statuses:

- `PASS`: meets the named acceptance condition with actual evidence.
- `SCOPED PASS`: covers only the named scope. It never satisfies a whole gate.
- `HOLD`: blocked by missing review, approval or dependency.
- `NOT RUN`: no actual execution or review exists. Missing evidence is never `PASS`.
- `FAIL`: an observed mandatory assertion or failure condition failed.
- `N/A`: only with a stated reason and separate reviewer acceptance. It is never used for an unavailable mandatory check.

Each record includes: ID, gate, edge ID, revision, artifact path and SHA-256, command or method, environment, platform, reviewer role, independence declaration, observed result, assertions, failure conditions, status, limits, date and any retest link.

Keep evidence outside agent-facing skill packages. Do not store secrets, private data or unredacted sensitive logs. Keep original expectations `NOT RUN`; add results separately.

Independence means a reviewer who did not author the skill, evidence or fix under review, and who did not see a hidden expected answer while producing the work. A maintainer review is not independent. The project owner authorizes scope and publication. The owner does not replace independent reviewers.

## 3. First workstream: seven required dependency edges

The plan starts here because dependency closure blocks release scope, installer closure and several skill claims. Each edge needs its own evidence bundle. One passing scenario does not validate another edge.

### Required edge list and order

Order by the smallest closure first, then by shared security foundations, then by the full backend chain:

| Order | Edge ID | Parent | Required dependency | Full required closure | R06 scenario | Specialist review |
|---:|---|---|---|---|---|---|
| 1 | R06-E05 | database-design | test-design | test-design, database-design | R06-E05 | No |
| 2 | R06-E06 | frontend-engineering | test-design | test-design, frontend-engineering | R06-E06, R06-C01, R06-C02 | No |
| 3 | R06-E07 | flutter-engineering | test-design | test-design, flutter-engineering | R06-E07 | No |
| 4 | R06-E01 | api-design | secure-coding | secure-coding, test-design, api-design | R06-E01 | Yes |
| 5 | R06-E02 | api-design | test-design | secure-coding, test-design, api-design | R06-E02 | Yes |
| 6 | R06-E04 | backend-engineering | test-design | secure-coding, test-design, api-design, backend-engineering | R06-E04 | Yes |
| 7 | R06-E03 | backend-engineering | api-design | secure-coding, test-design, api-design, backend-engineering | R06-E03 | Yes |

Each edge must stay `NOT VALIDATED` until its full bundle passes and an independent reviewer records the verdict. The order above is a work order. It does not make later edges depend on earlier administrative decisions, but transitive closure needs all skills in the chain to have evidence.

### Evidence required for each edge

Each edge bundle contains these items:

1. **Exact snapshot.** Candidate Git revision, registry SHA-256, skill IDs and maturity, dependency edge JSON, case fixture hashes and environment.
2. **Composition order.** A current preflight result for the matching R06 scenario. It must show every dependency before its dependent skill and keep `execution_authorized` false. The canonical full order is `secure-coding`, `test-design`, `api-design`, `backend-engineering` where the closure needs it. Record the exact command, output and log.
3. **Actual use of dependency guidance.** One reviewed scenario for the edge where the worker reads the dependency guidance before the parent skill. Preserve the task, selected guidance and revision, actual answer or plan, assertion-by-assertion result and every failure-condition disposition. Mark it maintainer-assisted or independent as observed. If a real target check applies, store its command, input, observed result and log.
4. **Negative control.** A missing or unvalidated dependency must block or remain unqualified. For the edge, record the expected block and observed result. A synthetic conflict check can show the preflight path, but it does not validate the edge.
5. **Skill reviews.** Independent reviews for both endpoints and every skill in the closure. The edge verdict cannot substitute for 12/12 skill reviews.
6. **Specialist review when required.** Edges R06-E01, R06-E02, R06-E04 and R06-E03 include `secure-coding` in the closure. They need the security specialist review and no open high or critical finding.
7. **Independent edge verdict.** A separate qualified reviewer reads the bundle, checks the assertions and failure conditions, and records `PASS`, `FAIL` or `HOLD` for that edge at that revision.

### Edge-specific checks

- **R06-E05: database-design needs test-design.** Test tenant-scoped uniqueness, concurrency and migration recovery. Use actual available database targets. Mark any unavailable engine `NOT RUN`. Do not use a Python model as proof of PostgreSQL or MySQL behavior.
- **R06-E06: frontend-engineering needs test-design, plus conditional accessibility.** Test loading, empty, error and filter states in an actual browser target. Record `frontend-accessibility` as deferred when the applicability condition is absent (R06-C01). Include it before test-design and frontend-engineering only when applicability is explicit (R06-C02). Do not claim assistive-technology behavior without an actual target.
- **R06-E07: flutter-engineering needs test-design.** Test repository, typed state, stale response and recovery behavior on an actual Flutter/Dart target. If that toolchain is unavailable, the edge remains `NOT RUN`.
- **R06-E01: api-design needs secure-coding.** Test authorization, input boundaries and sensitive-data handling before contract design. The security specialist must review the evidence and the skill scope.
- **R06-E02: api-design needs test-design.** Test pagination, conditional requests, stale mutation and compatibility. Its closure includes secure-coding through api-design.
- **R06-E04: backend-engineering needs test-design.** Test bounded retry, duplicate delivery, failure recovery and unauthorized unchanged state through the full closure.
- **R06-E03: backend-engineering needs api-design.** Test an authorized account update with transaction and failure-recovery checks. Preserve the public API contract and the dependency-first order through the full closure.

### Conditional edge

`frontend-engineering` also has one conditional edge to `frontend-accessibility`. It applies only when changed browser UI, interaction, semantic structure, focus, forms, navigation or responsive behavior has accessibility requirements. The edge is not automatic. Keep the deferred result and the explicit-inclusion result as separate records. This edge must be validated or explicitly excluded with a reviewer record before any release that claims the conditional behavior.

### Edge completion rule

Track each edge separately. An edge becomes `VALIDATED` only when:

- its exact-candidate preflight passes;
- the actual guidance-use and target records are complete for the applicable scope;
- negative controls are recorded;
- required skill and specialist reviews are complete;
- the independent reviewer records a verdict for the exact revision; and
- no unresolved high or critical finding applies.

Update the validated count only after that record exists. Do not count R06 scenarios as validated edges. Do not infer validated closure from the registry graph.

## 4. Evidence plan for the remaining public release gates

| Gate | Required evidence | Acceptance rule | Current state |
|---|---|---|---|
| G-OWNER: owner approval and scope | Explicit owner approval; exact version, channel, skill IDs, agents, platforms; artifact paths and hashes or `NOT RUN` before packaging | Signed exact scope; no inferred or empty scope | HOLD |
| G-INDEP: independent skill review | Reviewer identity and independence; all 12 skills and 41 references at one revision; findings, fixes, retests; 12/12 verdicts | All 12 skills pass; maintainer review does not count | HOLD, 0/12 |
| G-SEC: security specialist | Qualified specialist; secure-coding and dependent closure; R05 checks rerun on exact candidate; all findings closed | No open high or critical finding; attributable GO for approved scope | NOT RUN |
| G-BEHAV: behavior and targets | 170 frozen case IDs and fixture blobs; actual applicable target commands and logs; independent assertion and failure-condition acceptance; explicit `NOT RUN` or justified `N/A` | Applicable mandatory assertions pass under independent acceptance; text matches alone do not pass | HOLD |
| G-DEP: dependency closure | Complete bundle for each of 7 required edges; conditional applicability record; independent verdicts | 7/7 required edges pass on exact revision | HOLD, 0/7 |
| G-CI: exact-candidate CI | Linux x86_64, macOS arm64, Windows x86_64; CPython 3.13.x; raw logs for style, compile, validation, registry and full suite | All approved platforms pass on one exact candidate; cancelled job is not a pass | NOT RUN |
| G-NATIVE: native agent discovery | Fresh install, discovery, update, uninstall and rollback; actual host version; shared-root ownership checks | Every claimed agent passes on every approved platform; unclaimed adapters stay experimental | NOT RUN |
| G-RIGHTS: rights and notices | Source rights review; Apache-2.0 LICENSE, NOTICE and third-party notice inventory; no secrets or private data | Rights reviewer clears exact artifact contents | HOLD |
| G-SUPPLY: supply chain | Dependency versions, licenses and hashes; advisory pins; observed wheel hashes; SBOM or inventory; manifest; checksums; signature or attestation | Provenance and redistribution evidence passes independent review | HOLD |
| G-PKG: packaging and artifact verification | Nonempty approved scope; deterministic versioned artifact; sorted manifest with SHA-256; clean extraction; excludes drafts, tests and rubrics; recovery and rollback test | Exact artifact bytes pass clean-checkout and extraction checks | NOT RUN |
| G-PUB: publication authorization | All earlier gates GO on exact revision; written owner authorization naming channel, version and artifact hash; post-upload checksum check | Separate written authorization after every gate; never overwrite released bytes | HOLD |

## 5. Gate sequence

1. **Prepare the exact candidate.** Freeze the revision and record registry, scope and environment. Run the full local suite and exact-candidate CI. Fix confirmed defects, then use a new revision for evidence.
2. **Complete dependency edge evidence first.** Work through R06-E05, E06, E07, E01, E02, E04 and E03 in that order. Where a real target or reviewer is unavailable, record `NOT RUN` or `HOLD`; do not mark a pass.
3. **Complete skill reviews and specialist review.** Resolve findings, retest affected evidence, and keep reviewer verdicts tied to the exact revision.
4. **Close behavior, rights and supply-chain evidence.** Reconcile all 170 cases, source rights, notices, dependency hashes and provenance.
5. **Run exact-candidate CI and native discovery for claimed agents.** Use only the approved platform and agent matrix.
6. **Plan artifact verification only after the scope is nonempty and all review gates pass.** Packaging remains not started in this draft.
7. **Ask for owner release approval and then separate publication authorization.** Update the scope record only after approval. A `NO-GO` or empty scope blocks publication.

## 6. Immediate next step

The first concrete work item is the **R06-E05 bundle** for `database-design` needing `test-design`. It has no transitive skill chain, so it is the smallest complete edge record. The initial [reviewer handoff packet](reviewer-handoff-r06-e05.md) and [reviewer verdict template](release-evidence/R06-E05/reviewer-verdict-template.json) are drafted. Only the [local structural preflight record](release-evidence/R06-E05/preflight-local.json) is collected: the positive plan is `review-only` with order `test-design`, `database-design`, and both negative controls block. Target checks are **NOT RUN**, independent review is **NOT RUN**, the reviewer is **NOT ASSIGNED** and the edge remains **NOT VALIDATED**. The next items are R06-E06 and R06-E07 because they also use `test-design` directly. After those, add the API/security edges and finish with the backend chain.

Before that work starts, the project needs a separate qualified independent reviewer and available target toolchains for the scenarios it claims. This plan does not invent either one. If they are unavailable, the edge stays `NOT VALIDATED`.

## 7. Out of scope for this draft

This draft does not implement packaging, build archives, wheels or bundles. It does not create a tag, GitHub Release, publisher account, package registry entry, marketplace listing, public preview, remote update endpoint or announcement. It does not collect new approvals, promote skills or change the contract, registry, skill content, license or frozen cases. Packaging and publishing remain not started.
