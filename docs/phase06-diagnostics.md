# P15/P16 — opt-in contributor diagnostics

Native/manual is the default; these tools are not used automatically. Run only in trusted, explicitly authorized local directories. The Python 3.13 contributor environment and existing pinned dependencies are sufficient.

## P15 marker probe

```sh
python -m tools.context_probe --project . --scope .
python -m tools.context_probe --project /path/to/approved/project --scope web --scope mobile
```

The second command is an illustrative path; supply actual approved root/scopes. No default path, no recursive listing. Up to eight explicitly specified roots, maximum four relative components; hidden/sensitive/build/vendor segments rejected, path traversal/link/reparse checks via existing Workspace. Per scope checks thirteen fixed marker names plus .git (112 marker metadata operations at maximum, plus path validation). Only presence/status and fixed hints; no contents, environment, user home, secret paths, lockfile data, instructions, Git config/index/refs, shell, subprocess or network. No commands collected. Git presence is not branch/dirty state. Version, actual framework, ignore rules and unlisted roots unknown. Multiple JS lock markers flag ambiguity. Invalid/binary/large contents are not parsed. Permission errors/unsafe file links are flagged; scope-level failures block. Explicit scopes are user-approved; no promise of interpreting .gitignore. No hard wall-clock guarantee for OS I/O or protection from malicious concurrent filesystem mutation; use stable trusted local roots. No raw paths beyond provided relative scopes and fixed marker names in output. JSON contract schemas/context-snapshot.schema.json; code tools/context_probe.py. Manifest parsing, automatic monorepo discovery, actual versions, commands and Git state are deferred, not completed FR-018.

## P16 explicit plan

```sh
python -m tools.selection_plan --select backend-engineering --allow backend-engineering --allow api-design --allow secure-coding --allow test-design --draft-review
```

CLI validates its own canonical library fresh via tools.uas.build, then pure preflight accepts explicit requested and allowed IDs (local availability, not host installation), optional parent:child conditional choices and mode. No prompt or heuristic ranking. Validated-only by default; draft-review opt-in yields review-only if any selected/required package unvalidated. Invalid input, missing/disallowed dependency, deprecated skill, conflicting selected pair, cycle or unused conditional choice blocks with empty order. Conditional prose not interpreted; user explicitly chooses applicability or it is deferred. Stable sorted depth-first traversal, dependency before dependent, duplicate suppression. Maximum 128 records and selection/edge lists. Scope complexity O(V + E) excluding sorting/validation; small bounded graph. No reading reference contents for a plan beyond existing library validation, no reference loading into host, no execution. A plan-only result still grants no permission. Risk assessment and actual tools/authorization remain external; high-risk specialist hold preserved. No automatic task selection, budget scoring or host hook; FR-019 remains deferred. JSON contract schemas/selection-plan.schema.json.

```sh
python -m tools.selection_plan --select frontend-engineering --allow frontend-engineering --allow test-design --allow frontend-accessibility --include-conditional frontend-engineering:frontend-accessibility --draft-review
```

## Tests and evaluation

tests/phase04/test_phase06.py includes isolated temporary projects, empty and mixed roots, no-read/secret sentinel, no recursive discovery, bounds, symlink/hardlink, conflicting marker and synthetic dependency graph fixtures. tests/fixtures/phase06/selection-cases.json has 12 explicit-ID expected plans (including blocked cases). Report exact status/order matches and TP/FP/FN across selected IDs only; not native intent precision/recall. All 170 original behavioral cases unchanged NOT RUN. Source/requirement trace: research/phase06-discovery.md, ADR 0009, FR-017 partial extension, FR-018/019 deferred. No benchmark or native comparison until actual host evaluation. No release acceptance.
