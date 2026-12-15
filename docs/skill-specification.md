# P08 — Canonical skill authoring specification

**Profile:** UAS metadata schema 0.1.0 | **Date verified:** 2026-12-15 | **Status:** design, not production implementation.

## 1. External standard versus project rules

Official [Agent Skills specification](https://agentskills.io/specification) defines a directory with SKILL.md, YAML frontmatter and Markdown. Required name: 1–64 chars, lowercase alphanumeric/hyphen, no leading/trailing or repeated hyphen, matches parent. Project uses conservative ASCII pattern ^[a-z0-9]+(?:-[a-z0-9]+)*$ (host variations not assumed). Required description: 1–1024 chars, purpose and activation; project also rejects whitespace-only. Standard optional fields: license (string), compatibility (1–500 chars), metadata (string map), allowed-tools (experimental string). Project rejects allowed-tools and unknown frontmatter fields; permission never granted via content. Optional license is omitted until rights established; if used it must agree with actual rights and bundled license. These stricter choices are project rules, not upstream requirements. The upstream recommends concise body and on-demand resources (<5,000 tokens, under 500 lines); project aims <=250 lines, <=3,000 measured tokens when tokenizer available, with documented exceptions. Use relative links one level from main skill, no unsafe external/local traversal. Phase 04 project profile checks CommonMark inline/reference links and images, disallows raw HTML and ambiguous encoded paths; place HTML/code examples in fenced code blocks. Reference external documentation via attributed URL, not auto-fetch.

## 2. Canonical layout

- skills/<id>/SKILL.md and skill.yaml required; references/ and tests/cases.json required by project when authoring released skills; scripts/ and assets/ only if justified, reviewed and authorized, no auto-execution.
- templates/skill/ is a complete illustrative scaffold with name and id skill, not a planned or discoverable skill. Clone into selected approved catalog ID, derive all values from research/catalog and replace the example content, including examples and tests; do not ship unchanged. tests/fixtures/skills/valid/fixture-review/ is a structurally valid example, not a catalog candidate or accepted skill.
- Registry scans only skills/ explicit root; tests/templates excluded. Fixture validation uses explicit paths and does not require a catalog entry; actual production skills must match catalog ID/domain and source ledger.
- Native/manual host consumes standard SKILL.md and necessary in-root references. Host directory mapping is determined from verified docs/version at P18, not hardcoded or guaranteed. Custom skill.yaml may be retained as inert data; never expect native host to enforce it. Preserve canonical ID and approved guidance/resources, no vendor fork; document manual fallback. Keep evaluation fixtures, grading rubric, controller records and metadata containing evaluation details outside subject-agent discovery and distribution. Agent-facing Markdown must not link to evaluation fixtures; verify relative links in the projected guidance/resources alone. No installer in Phase 03.

## 3. Metadata contract

[skill.schema.json](../schemas/skill.schema.json) is JSON Schema Draft 2020-12 (official https://json-schema.org/draft/2020-12/). Metadata is YAML 1.2 object; JSON is valid subset, used in fixtures for unambiguous parsing. No implicit default injection/coercion, all keys required, arrays explicitly empty when not applicable. Strict unknown-field rejection at every defined object. Dates use format assertions (validator must enable date/URI checking); no remote schema resolution. Schema_version exact 0.1.0; unsupported version E_SCHEMA, no auto-migrate.

| Field | Type and rule |
|---|---|
| schema_version, id, version | Exact schema version; ASCII stable ID equal folder and frontmatter name; skill version numeric SemVer core (pre-release/build suffix not supported by this profile, extend only with ADR). |
| domain, title | Catalog leaf ID (dotted); descriptive nonempty title. |
| activation | Nonempty signals and exclusions, bounded unique text arrays. |
| prerequisites | Nonempty context/environment conditions; explicit unavailable behavior in SKILL.md. |
| required_dependencies | Unique stable IDs; required graph must resolve and be acyclic. |
| conditional_dependencies | Unique {id, when} records, nonempty evidence-readable condition; no executable expression, distinct target IDs; evaluate only when justified. |
| conflicts | Unique IDs; symmetric in catalog; no self-edge or overlap with any dependency. |
| permissions | Explicit read none/approved-scope; write/network/process/external none/requires-authorization; declarative requests, never grants. Missing key invalid; default deny when not known. |
| risk | low/moderate/high/critical; high/critical require specialist review, no dangerous action by metadata. |
| compatibility | Stacks, version evidence, unverified/documentation-verified/behavior-tested; latter requires external exact host/version run records. |
| sources | Source ID, title, HTTP(S) URL, version, checked date, supported claim, reuse status and license note; unique IDs, central ledger links; unverified rights block redistribution. |
| quality_gates | Unique gate IDs, criterion and verification method; no automatic PASS. |
| lifecycle | draft/reviewed/validated/deprecated, owner role, evidence list, deprecation null or reason/replacement. Reviewed/validated/deprecated require evidence; deprecated requires reason, optional replacement ID. Planned exists in catalog only; canonical packages start draft. |

Schema validates shape, not truth, source availability, duplicate source/gate/conditional target IDs, directory name, catalog membership, self-dependencies, graph, conflicts, resource paths or approval. Phase 04 cross-file validator implements those separately; required graph acyclic, selected conditional graph checked; replacement ID resolves and cannot be self/cyclic. Source IDs and exact source URLs match the approved central ledger; URL changes require a reviewed ledger update. This structural equality check does not authenticate source content, licenses or review. Version in metadata and optional frontmatter metadata.version agree if present. Valid schema does not imply content reviewed or behavior tested.

## 4. Authoring and decision contract

P12 research official domain sources and record versions/claims/rights; P13 selects one approved catalog ID; P14 batches at most three dependency-ready skills. Include purpose, when/when not, prerequisites, MUST/MUST NOT/SHOULD/MAY rules, conditional stepwise decision workflow, boundaries, failure recovery, edge cases, security/privacy, quality checks and correct/incorrect examples. Keep domain instructions practical and proportionate. Shared policies apply but essential permission/safety constraints stay in main body for standalone installation. Use in-root focused references only, no secret content, executable payload or instruction to bypass host controls.

Define labeled evaluation cases: positive, negative, ambiguous, multi-skill, version mismatch, missing context, plus safety case when relevant. Each contains prompt, expected activation true/false/null (abstention/clarify), measurable outcome assertions, failure conditions, status NOT RUN in the expectation fixture. Record actual artifact revision, host/model/version, settings and observed evidence separately; never replace fixture status with a result. Phase 09 validator rejects unsupported fixture schema versions, unknown categories and result claims in fixtures. Never infer PASS from syntax.

## 5. Validation and errors

Order: approved root and limits (E_PATH/E_SYMLINK/E_LIMIT), safe YAML (E_YAML), frontmatter profile (E_FRONTMATTER), metadata schema and version (E_SCHEMA), identity/catalog (E_ID/E_CATALOG), sources (E_SOURCE), resource paths (E_RESOURCE), dependency/cycle/conflict (E_DEPENDENCY/E_CYCLE/E_CONFLICT), release maturity/rights/evidence (E_RELEASE). No mutation on failed checks. Stable sanitized diagnostics and exit codes in interface map.

For Phase 03 design-only checks, run from repository root:
```bash
python tests/phase03/verify_design.py
```
Requires Python 3 and locally available jsonschema (Draft202012Validator with FormatChecker) and PyYAML; these are verification-only dependencies, not production framework dependencies. Script uses controlled explicit fixture paths and a restricted fixture frontmatter parser; PyYAML is not claimed as the final YAML 1.2 parser. It checks schema metaschema, sample metadata, negative mutations, illustrative frontmatter and fixture categories. It does not scan arbitrary repos or implement production validator. For upstream format verification, if skills-ref is installed from verified source, run `skills-ref validate ./tests/fixtures/skills/valid/fixture-review`; upstream tool NOT RUN until actual execution. Phase 04 will implement and test the full validator/registry, including safe YAML 1.2 parsing, resource/graph/filesystem controls and commands; Phase 05/09 run behavioral tests. See Phase 03 verification report for actual results.

## 6. Definition of done and review

A new canonical skill stays draft until source-backed domain scope and exclusions, valid metadata and standard frontmatter, resolved dependencies/conflicts and links, concise standalone guidance, permission boundary, workflow/recovery, test fixtures and actual applicable checks are present. Independent reviewer checks exact diff and sources, high/critical findings resolved; reviewer evidence moves to reviewed. Validated needs actual applicable checks and review evidence; unavailable host behavior remains NOT RUN and corresponding claims withheld. Release only validated scope with rights/provenance and mandatory closure. Deprecate with reason/evidence and migration/replacement when applicable; preserve stable IDs.
