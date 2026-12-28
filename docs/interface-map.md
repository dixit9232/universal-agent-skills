# P07 — Interface and data contract map

Design-only typed contracts. Serialize as UTF-8 JSON with explicit schema_version where persistent. IDs ASCII stable; relative normalized POSIX paths; no absolute paths or raw secrets in outputs. Every error includes code, path (relative or omitted), pointer, severity, sanitized message. All inputs untrusted; no function grants permissions. FR references from SRS.

| Boundary | Input | Output and invariants | Scope |
|---|---|---|---|
| SkillReader (FR-001/NFR-002) | approvedRoot, relativePath, limits | Result<bytes,Diagnostic>; bounded regular file, root-contained, no symlink; reject ambiguous case/encoding | Phase 04 |
| MetadataParser (FR-003/NFR-003) | bounded bytes, format | Result<unknown,Diagnostic[]>; YAML 1.2 single doc, no duplicate keys/tags/aliases; no execution | Phase 04 |
| SkillValidator (FR-003) | parsed frontmatter, skill.yaml, relative directory, resource inventory, catalog, source IDs | ValidationReport {valid,diagnostics[]}; strict schema, matching IDs/name/version, links, release constraints; no writes | Phase 04 |
| DependencyGraph (FR-004/007) | map of id to required/conditional/conflict IDs; optional selected set/context | GraphReport {order[],missing[],cycles[],conflicts[],diagnostics[]}; stable topological order on required graph; conditional edges evaluated only with explicit context, no cycles in selected graph | Phase 04 checks; composition future |
| RegistryBuilder (FR-002) | validated canonical skills, catalog, source ledger | Registry {schema_version,skills[] sorted by id}; entry {id,description,version,path,domain,maturity,required_dependencies,conditional_dependencies,conflicts,source_ids}; only canonical files, no timestamps/absolute paths | Phase 04 |
| RegistryWriter (NFR-006/011) | valid complete registry, explicit approved output | Result<{relative_path,digest},Diagnostic>; stable LF bytes; staged write, recheck root and existing file, atomic rename where supported, no partial output | Phase 04 |
| StackDetector (FR-018) | approved workspace root, manifest allowlist, read budget | ContextEvidence {stack[],versions[],unknowns[],evidence_paths[],confidence}; no secret scan, no execution, unknown not guessed | Deferred |
| Router (FR-019) | task intent, context evidence, registry, policy | Selection {selected_ids[],excluded_ids[],reasons[],required_closure[],conflicts[],status}; deterministic scoring/tie-break by ID, safe abstention; no tool calls | Deferred |
| PolicyEvaluator (FR-008/020) | proposed action, explicit authorization/capabilities, policy constraints | Decision {allow/deny/unknown,rule_ids[],reason}; unknown denies high-risk action; only advisory unless actual action intercepted by authorized host | MVP text only; runtime deferred |
| WorkflowPlanner (FR-020) | selection, context, requirements, capabilities | Plan {stages[],edges[],gates[],rollback[],status}; DAG, conditional stages, no automatic execution; failed required gate blocks dependent stages | Deferred |
| HostAdapter (FR-021) | canonical package, verified host/version/capabilities, explicit scope | AdapterPlan {files[],mapping[],checks[],warnings[]}; source digest, no silent overwrite; manual fallback | Deferred |
| Installer (FR-022) | AdapterPlan, target inventory, explicit approval, verified backup | TransactionReport {owned_paths[],before_after_hashes[],state,rollback_status,diagnostics[]}; dry-run default, recheck path/inventory, preserve unrelated files | Local preview implemented (ADR 0013); native/release HOLD |
| EvaluationHarness (FR-012/016) | labeled fixtures, exact artifact revision, available host/model/settings | RunReport {fixture_id,expected,observed,status,evidence,environment}; no fabricated run, sanitized logs, aggregate denominators explicit | Fixture design now; runner Phase 09 |

## Versioning and error taxonomy

Schema version 0.1.0; exact version gate initially. Stable codes: E_IO, E_PATH, E_SYMLINK, E_LIMIT, E_YAML, E_FRONTMATTER, E_SCHEMA, E_ID, E_CATALOG, E_SOURCE, E_DEPENDENCY, E_CYCLE, E_CONFLICT, E_RESOURCE, E_RELEASE, E_PERMISSION, E_INTERNAL. Exit 0 success, 1 invalid content, 2 usage/I/O/internal; failed checks do not change generated output. No auto-coercion/default insertion in validation; schema defaults are documentation only. Error sorting by relative path, code, pointer; never leak input secrets. Host compatibility records use docs/install/behavior status independently.

## Contract evolution

Additive optional fields require explicit schema migration if unknown-field strictness changes. New schema version includes migration notes and fixtures; old snapshot remains readable by matching validator. Optional modules use contracts but cannot change canonical standard format or require network.

## Phase 06 narrow diagnostic contracts

ContextMarkerProbe: explicit approved root and at most eight relative scopes → context-snapshot.schema.json, marker presence only; zero content bytes/commands. ExplicitSelectionPreflight: validated local registry, requested/allowed IDs, explicit conditional choices and mode → selection-plan.schema.json; dependency-first plan or blocked, no authority. FR-017 contributor extension; full StackDetector/Router above remain deferred under ADR 0007/0009.
