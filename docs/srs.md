# P06 — Software requirements specification (SRS)

Version 0.1.0 design baseline; implementation pending. MUST is required for its target scope; SHOULD requires documented exception; MAY is deferred unless approved requirement/ADR. v0.1.0 contains only content and minimum local tooling. Components are logical modules, not separate services. Acceptance below is normative for this project, not a claim of an external standard or implemented enforcement. Source context: charter, research/standards.md, registry/skill-catalog.yaml; P07/P08 refine interfaces.

## Interfaces and constraints

Input: UTF-8 Markdown and YAML 1.2 data in explicitly approved roots, JSON Schema 2020-12 custom metadata, approved catalog and source records. Output: deterministic registry JSON, sanitized structured diagnostics, human-readable local checks. Generated files never override canonical content. Unknown or unsupported inputs fail closed for security-sensitive decisions. Native host discovery/execution is external; manual mode is documented. No required network or paid API. See architecture/interface-map for optional contracts.

## Requirements

### FR-001 — Canonical skill package
Priority: MUST | Target: v0.1.0 | Component: Content

Rationale: Portable source and no divergent copies.

Acceptance: Maintain one SKILL.md per released skill under skills/<id>/; standard name and description valid; parent matches name; custom data in skill.yaml.

Dependencies: None. Verification T-F001: Inspect standard frontmatter, directory names and metadata identity. Status: NOT RUN (design only).

### FR-002 — Discover and index skills
Priority: MUST | Target: v0.1.0 | Component: Registry

Rationale: Reproducible discovery without runtime service.

Acceptance: Scan only explicit canonical roots; produce sorted registry with identity, path, description, version, maturity, domain, dependencies and source IDs; reject duplicate IDs.

Dependencies: FR-001. Verification T-F002: Two unchanged runs produce identical bytes; duplicate ID fails. Status: NOT RUN (design only).

### FR-003 — Validate content and metadata
Priority: MUST | Target: v0.1.0 | Component: Validator

Rationale: Prevent malformed packages.

Acceptance: Validate YAML/frontmatter, strict custom schema, required resources and catalog identity; report stable error codes/path; never execute skill text.

Dependencies: FR-001. Verification T-F003: Valid fixture passes; malformed, missing and unknown field fixtures fail. Status: NOT RUN (design only).

### FR-004 — Dependency integrity
Priority: MUST | Target: v0.1.0 | Component: Graph

Rationale: Avoid broken or cyclic skill packs.

Acceptance: All required/conditional targets exist, self dependencies forbidden, required graph acyclic, release mandatory dependencies included; optional cycles detected at composition.

Dependencies: FR-002. Verification T-F004: Missing target, self-edge, cycle and incomplete release closure fail. Status: NOT RUN (design only).

### FR-005 — Activation and exclusions
Priority: MUST | Target: v0.1.0 | Component: Content

Rationale: Prevent overactivation and ambiguity.

Acceptance: Each skill provides explicit task signals, exclusions, examples, prerequisites and outcome; documented manual selection available. No guarantee of native activation.

Dependencies: FR-001. Verification T-F005: Review six labeled scenario categories and at least two non-activation examples. Status: NOT RUN (design only).

### FR-006 — Context prerequisites
Priority: MUST | Target: v0.1.0 | Component: Content

Rationale: Avoid invented stack information.

Acceptance: Skills specify minimal task/stack/version context; distinguish verified, unknown and not applicable; stop unsafe work when required context unavailable.

Dependencies: FR-005. Verification T-F006: Unknown stack/version and missing prerequisite fixtures return bounded guidance or blocked status. Status: NOT RUN (design only).

### FR-007 — Manual composition and conflict handling
Priority: MUST | Target: v0.1.0 | Component: Graph

Rationale: Safe reuse across domains.

Acceptance: Document dependency order, conditional edges, symmetric conflicts and policy precedence; block unresolved hard conflict; no automatic runtime promised.

Dependencies: FR-004, FR-005. Verification T-F007: Conflicting skills scenario documents conflict, safe fallback and no automatic execution. Status: NOT RUN (design only).

### FR-008 — Shared policy and permissions
Priority: MUST | Target: v0.1.0 | Component: Policy

Rationale: Prevent skill text expanding authority.

Acceptance: Document authority, data access, side effects, secrets, destructive/external approvals, failure and review rules; distinguish advice from enforceable controls.

Dependencies: FR-001. Verification T-F008: Review hostile instructions and unauthorized write/network cases; validator cannot grant permissions. Status: NOT RUN (design only).

### FR-009 — Portable workflows
Priority: MUST | Target: v0.1.0 | Component: Content

Rationale: Proportionate task delivery.

Acceptance: Define small-task and multi-domain workflow guidance with checkpoints, prerequisites, evidence and rollback; do not claim engine executes it.

Dependencies: FR-007, FR-008. Verification T-F009: Walkthrough: small fix, feature, migration, failed gate; no dependent action after failure. Status: NOT RUN (design only).

### FR-010 — Manual installation and discovery
Priority: MUST | Target: v0.1.0 | Component: Docs

Rationale: Works with no native support or runtime hooks.

Acceptance: Document inspect/copy/pin procedure using verified host-specific path only when known; fallback read SKILL.md and referenced files; no automatic overwrite.

Dependencies: FR-001, FR-008. Verification T-F010: Clean local copy walkthrough and no-native-host fallback. Status: NOT RUN (design only).

### FR-011 — Manual update, rollback and uninstall
Priority: MUST | Target: v0.1.0 | Component: Docs

Rationale: Safe lifecycle without custom installer.

Acceptance: Document inventory, source revision, backup, compare, consent, verification, restore and removal of owned files only; preserve unrelated edits.

Dependencies: FR-010. Verification T-F011: Simulated conflicting file, failed update and restore; unrelated files unchanged. Status: NOT RUN (design only).

### FR-012 — Evaluation fixtures
Priority: MUST | Target: v0.1.0 | Component: Eval

Rationale: Quality beyond syntax.

Acceptance: Each skill has positive, negative, ambiguous, multi-skill, version-mismatch and missing-context cases; outcome assertions and safety cases; actual results separate. Cover all 170 frozen cases with recorded manual-scope assisted analysis and actual applicable target checks. Reviewer-aware analysis is not blind/native behavior; independent acceptance remains required.

Dependencies: FR-005, FR-006, FR-008. Verification T-F012: Fixture set covers all six categories, measurable expected outputs and safety failures. Status: NOT RUN (design only).

### FR-013 — Compatibility evidence
Priority: MUST | Target: v0.1.0 | Component: Docs

Rationale: Evidence-controlled interoperability.

Acceptance: Provide verified portable manual selection, guidance/resource access and composition; track host, version, platform, evidence links/date and separate docs/install/behavior statuses. Native qualification is mandatory only for a claimed native integration, not for the manual-only release scope. Unavailable hosts remain NOT RUN and unclaimed.

Dependencies: FR-010, FR-012. Verification T-F013: Matrix review verifies status labels and claims against H01–H12 where available. Status: NOT RUN (design only).

### FR-014 — Provenance and lifecycle
Priority: MUST | Target: v0.1.0 | Component: Content

Rationale: Maintain trustworthy releases.

Acceptance: Each released skill records stable ID, version, sources, attribution/rights review, owner role, maturity and deprecation/replacement; only validated release skills distributed.

Dependencies: FR-001, FR-012. Verification T-F014: Source references resolve, approved reuse status, lifecycle transition evidence and no planned skill in release. Status: NOT RUN (design only).

### FR-015 — Documentation and contribution
Priority: MUST | Target: v0.1.0 | Component: Docs

Rationale: Usable and maintainable by contributors.

Acceptance: README, quickstart, authoring, security, contribution and troubleshooting docs link to actual commands and source decisions; accessible plain Markdown.

Dependencies: FR-003, FR-010, FR-011. Verification T-F015: Link and command checks from clean checkout, readable examples and contributor workflow. Status: NOT RUN (design only).

### FR-016 — Release evidence and gates
Priority: MUST | Target: v0.1.0 | Component: Eval

Rationale: No unverified production claim.

Acceptance: Trace all applicable mandatory requirements to actual checks under the approved manual-first scope (ADR 0012); record independent review, findings, limitations, source versions and changelog; block unresolved high/critical issues. Do not equate manual analysis with native execution or waive independent acceptance.

Dependencies: FR-003, FR-004, FR-012, FR-013, FR-014. Verification T-F016: Release checklist rejects failing/missing applicable evidence and unsupported compatibility claims. Status: NOT RUN (design only).

### FR-017 — Local command interface
Priority: SHOULD | Target: v0.1.0 | Component: Validator

Rationale: Reproducible contributor checks.

Acceptance: Expose validate and generate-registry commands with deterministic diagnostics and documented exit codes; no network at runtime. Minimal CLI only.

Dependencies: FR-002, FR-003. Verification T-F017: Run both commands on good and bad inputs, observe exit status; offline test. Status: NOT RUN (design only).

### FR-018 — Read-only stack detector
Priority: MAY | Target: future | Component: Context

Rationale: Only justified by measured need.

Acceptance: Inspect approved manifest allowlist only; emit typed evidence, confidence and unknowns; never scan secrets; no tool execution.

Dependencies: FR-008. Verification T-F018: Empty, mixed-stack, unsafe-path and secret-bearing fixtures. Status: NOT RUN (design only).

### FR-019 — Intelligent routing
Priority: MAY | Target: future | Component: Router

Rationale: Possible improvement to native selection.

Acceptance: Rank candidate IDs using intent/context, exclusions and evidence; expand dependencies, explain conflicts and decisions, safe abstention.

Dependencies: FR-004, FR-007, FR-018. Verification T-F019: Labeled dataset, precision/recall and false activation comparison against baseline. Status: NOT RUN (design only).

### FR-020 — Workflow and policy engine
Priority: MAY | Target: future | Component: Planner

Rationale: Optional coordination.

Acceptance: Create typed plan-only graph with permission check result, gates, outputs and rollback; no execution by default.

Dependencies: FR-008, FR-009, FR-019. Verification T-F020: Graph cycles, failed stages and unauthorized actions rejected or blocked. Status: NOT RUN (design only).

### FR-021 — Host-specific packaging
Priority: MAY | Target: future | Component: Adapter

Rationale: Avoid manual drift only where necessary.

Acceptance: Generate adapter artifacts from canonical content, never fork guidance; detect host capability and fall back if unsupported.

Dependencies: FR-010, FR-013. Verification T-F021: Round-trip canonical identity/hash, H01–H12 relevant checks. Status: NOT RUN (design only).

### FR-022 — Transactional local installer
Priority: MAY | Target: future | Component: Installer

Rationale: Optional after gap evidence.

Acceptance: Dry-run explicit target, detect ownership/collisions, verified backup, staged update, journal, rollback, safe uninstall; refuse unsafe path.

Dependencies: FR-011, FR-021. Verification T-F022: Collision, interruption, edited file, symlink, rollback and idempotent uninstall fixtures. Status: NOT RUN (design only).

### NFR-001 — Zero mandatory cash and local-first
Priority: MUST | Target: v0.1.0 | Component: All

Rationale: Budget and portability.

Acceptance: No required paid model, API, cloud database, hosting or network during normal validation after tooling available; docs usable offline.

Dependencies: FR-001. Verification T-N001: Inspect dependency/data flow; run offline with preinstalled dependencies. Status: NOT RUN (design only).

### NFR-002 — File boundary safety
Priority: MUST | Target: v0.1.0 | Component: Validator

Rationale: Prevent file escape.

Acceptance: Reject absolute paths, traversal, symlinks/junctions/reparse points where detectable, nonregular files, and paths outside trusted root; fail closed on uncertain path. No writes except explicitly requested generated registry under approved root.

Dependencies: FR-002, FR-003. Verification T-N002: Adversarial filesystem fixtures on supported platforms; outside sentinel untouched. Status: NOT RUN (design only).

### NFR-003 — Bounded strict parsing
Priority: MUST | Target: v0.1.0 | Component: Validator

Rationale: Prevent parser abuse and ambiguity.

Acceptance: YAML 1.2 safe data only; reject aliases, duplicate keys, custom tags, multi-doc inputs, unknown metadata fields; enforce byte/depth/collection limits before schema validation.

Dependencies: FR-003. Verification T-N003: Duplicate/tag/alias/multi-doc/oversize/deep fixtures rejected without executing or hanging. Status: NOT RUN (design only).

### NFR-004 — Privacy and secrets
Priority: MUST | Target: v0.1.0 | Component: All

Rationale: Local privacy.

Acceptance: No telemetry by default, no automatic external data transfer, no credential contents in logs/registry/fixtures; redact sensitive diagnostics.

Dependencies: FR-008. Verification T-N004: Inspect network code/permissions and secret-sentinel logging; no transmission. Status: NOT RUN (design only).

### NFR-005 — Supply chain and licensing
Priority: MUST | Target: v0.1.0 | Component: All

Rationale: Protect contributors and licensing.

Acceptance: Pin tool dependencies and lockfile, verify source/license/NOTICE, no scripts on discovery or dependency install by default; scoped CI permissions and no secrets for untrusted PRs.

Dependencies: FR-014, FR-016. Verification T-N005: Dependency/license ledger review, frozen install, CI workflow inspection, malicious script fixture. Status: NOT RUN (design only).

### NFR-006 — Deterministic outputs
Priority: MUST | Target: v0.1.0 | Component: Registry

Rationale: Reproducibility.

Acceptance: Stable lexicographic ordering and LF UTF-8 outputs; no absolute paths, timestamps or environment identifiers in generated index; no mutation on failed validation.

Dependencies: FR-002. Verification T-N006: Compare generated hashes across reruns and supported platforms. Status: NOT RUN (design only).

### NFR-007 — Performance and resource budgets
Priority: SHOULD | Target: v0.1.0 | Component: Validator

Rationale: Bounded behavior without fabricated benchmarks.

Acceptance: Initial limits: 128 KiB per SKILL.md/metadata, 2 MiB per reference, max depth 32, max 10,000 skill dirs and 100,000 entries overall; profile typical 12/100/1000-skill fixtures. Proposed target p95 <=5s for 100 skills on declared reference machine; calibrate before release.

Dependencies: FR-003, NFR-003. Verification T-N007: Benchmark cold/warm repeated runs, report machine, p50/p95 and peak RSS; no claim without measured data. Status: NOT RUN (design only).

### NFR-008 — Context efficiency
Priority: SHOULD | Target: v0.1.0 | Component: Content

Rationale: Reduce context cost.

Acceptance: Aim for main SKILL.md <=250 lines and <=3,000 tokens when tokenizer available; review exceptions, progressive references one level deep; standard recommendation <=500 lines and <5,000 tokens.

Dependencies: FR-001. Verification T-N008: Count lines/bytes; report actual tokenizer/model if measured; no estimates as actual. Status: NOT RUN (design only).

### NFR-009 — Documentation accessibility
Priority: MUST | Target: v0.1.0 | Component: Docs

Rationale: Inclusive documentation.

Acceptance: Use meaningful headings, descriptive links, text equivalents for diagrams, no color-only statuses; plain-text commands and keyboard-friendly structure.

Dependencies: FR-015. Verification T-N009: Review rendered and raw Markdown; no missing text equivalents. Status: NOT RUN (design only).

### NFR-010 — Versioning and compatibility
Priority: MUST | Target: v0.1.0 | Component: All

Rationale: Backward compatibility.

Acceptance: Version metadata schema separately; reject unsupported schema versions; stable released IDs; document migration, deprecation and rollback; don't silently rewrite user files.

Dependencies: FR-014, FR-011. Verification T-N010: Unsupported schema and migrated sample; old snapshot remains readable; explicit migration report. Status: NOT RUN (design only).

### NFR-011 — Diagnostics and observability
Priority: MUST | Target: v0.1.0 | Component: Validator

Rationale: Troubleshooting without sensitive leakage.

Acceptance: Stable code, relative path, JSON pointer and severity; sanitized message; actionable failure; exit 0 success, 1 invalid input, 2 usage/I/O/internal error; no partial output.

Dependencies: FR-003. Verification T-N011: Malformed and I/O failure fixture; stable code/exit, output unchanged. Status: NOT RUN (design only).

### NFR-012 — Modularity and maintainability
Priority: MUST | Target: v0.1.0 | Component: All

Rationale: Avoid architecture drift.

Acceptance: Canonical content independent of runtime, validators pure where possible, adapters depend on contracts not vice versa; minimal dependency set and reviewable batches <=3 skills.

Dependencies: FR-001, FR-003. Verification T-N012: Review dependency direction, import boundaries and repository layout. Status: NOT RUN (design only).

### NFR-013 — Portability
Priority: MUST | Target: v0.1.0 | Component: All

Rationale: Vendor/platform neutrality.

Acceptance: Portable UTF-8 Markdown, relative paths and platform-independent metadata; validate on Linux/macOS/Windows where accessible; disclose untested platforms; manual use independent of Node.

Dependencies: FR-001, FR-010. Verification T-N013: Platform/path/case-collision fixtures; verify actual environments separately. Status: NOT RUN (design only).

### NFR-014 — Evidence honesty and safety
Priority: MUST | Target: v0.1.0 | Component: Eval

Rationale: Trustworthy release.

Acceptance: Record PASS/FAIL/NOT RUN/N/A with actual artifact, version/date and scope; prohibit fabricated results; keep structural, maintainer scenario, target execution, native execution and independent verdict evidence distinct. All applicable unauthorized-action checks must pass before manual-content acceptance; host safety claims require actual host enforcement observations.

Dependencies: FR-012, FR-013, FR-016. Verification T-N014: Review ledger and adversarial evals; claims match executed evidence. Status: NOT RUN (design only).


## Acceptance and traceability

36 requirements (22 functional, 14 nonfunctional); 28 MUST in initial scope. Verification IDs are stable; changes require traceability update. Release evidence records exact test inputs, expected/actual, status, environment and artifact revision. Design tests do not substitute for implementation/runtime checks. Optional requirements are N/A for content-first release unless activated via ADR.

## R01 qualification scope (2026-12-16)

[ADR 0012](adr/0012-manual-first-qualification.md) and [R01 protocol](r01-qualification.md) govern the manual-first release target. No requirements deleted or priority downgraded. FR-004 requires actual applicable manual composition and independently validated required closure; structural graph PASS is not enough. FR-010/011 require tested reversible manual projection/lifecycle. FR-014 remains validated-only for stable distribution. Native compatibility records remain maintained with NOT RUN statuses until evidenced. No mandatory external AI agent or paid API. No release approval.
