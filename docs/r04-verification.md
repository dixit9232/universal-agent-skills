# R04 — Executable synthetic engineering targets

Date: 2026-12-16. Baseline 1898ef29b88898852a4ea68da61e3812ea2b32a5. ADR 0012 manual-first scope; no new mandatory spend, dependencies, privileged action, actual application/host execution or independent review. Synthetic targets are contributor-only, not distributed skills. Original R03 records and frozen fixtures unchanged.

## Evidence inventory

- [Local evidence](r04-local-evidence.json): exact source blobs, exit codes and raw structured observations from installed Python 3.13.5, PyJWT 2.13.0, Chromium 144.0.7559.96/Playwright 1.57.0 and Node v22.16.0. Executed byte-identical source copies; verified Git blob identities. No installs. Browser context offline; synthetic HTML and no real secrets. Chromium file navigation initially blocked; used set_content without changing policy. Initial JWT short-key warning fixed using 64-byte synthetic random key.
- [CI evidence](r04-ci-evidence.json): original candidate 7d4a9072be043bd1f06738b342633e488a57cc0a, run 49694205076. Ubuntu 152 PASS, Windows 150 PASS/2 expected skips; nine executable methods PASS on each. macOS queued at checkpoint. Additional structural run 49694474941 not counted until reconciled. Original logs include query plans, timing samples, controlled traceback, Git diff/commit hashes and HTTP/queue observations.
- [Engine workflow](https://github.com/dixit9232/universal-agent-skills/actions/runs/49694474874): exact candidate f3d4356f96004c71aeab04c6aa6aa56cf0467057. Both installed engine jobs PASS: PostgreSQL 18.7 job 153076149391, MySQL 8.4.13 job 153076149796. No installation, sudo, system service changes or external service connection; socket-only disposable clusters.
- [Assertion follow-up](r04-assertion-followup.json): all 35 previously missing assertions across 30 cases mapped to scoped evidence or limitations. 20 scoped synthetic demonstrations, 6 partial, 9 NOT RUN. Original application acceptance remains NOT RUN for every row; no rewrite of historical R03.

## Actual observations

| Target | Observed result |
|---|---|
| SQLite owner update | Allowed update, three denied attempts unchanged, bound literal round trip. |
| SQLite unique constraint | Concurrent same-tenant insertion yields one inserted, one rejected; other tenant allowed. |
| Retry mutation | Unsafe lost-response retry produced two effects; durable intent and effect transaction produced one. No real charge. |
| Query plan | 20,000 rows, same 200-row result; scan and temporary sort replaced by covering index. Five timing samples each, not a production latency claim. |
| SQLite teaching queue | Three persisted jobs recovered after injected outage; max two per tick, max three attempts; logical clock, not actual broker/backoff. |
| Loopback HTTP | Unsafe proxy leaked synthetic identity across tenants; corrected private/no-store policy returned four expected outcomes, no cached private entries. No real production SLA. |
| Python debugging | IndexError traceback reproduced; empty/nonempty oracles verified after guard. Controlled thread interleaving failed once of 20 deliberately scheduled trials, not a natural race rate. |
| Git | Actual staged diff, commit path, unrelated dirty work preservation and non-forced local bare ref readback. No network/real remote. |
| JWT | 1 valid accepted, six invalid rejected; version-matched official API docs checked at https://pyjwt.readthedocs.io/en/2.13.0/api.html. No token/key printed. |
| Chromium | 20px target, contrast 3.544886 and obstructed focused center corrected to 24px, contrast 7.455178 and visible center. Associated label and literal markup-safe text verified. Not full accessibility conformance or screen-reader verification. |
| Node | 100 ms bounded synthetic CPU work over actual loopback HTTP, blocking timer max gap 111.925 ms, worker variant 46.319 ms (single sample per mode). No throughput guarantee. |
| PostgreSQL | Duplicate unique index concurrent creation rejected, invalid index observed, transaction restriction observed, recovered valid index after reviewed synthetic cleanup. |
| MySQL | Implicit commit and DDL persistence after rollback observed; pre-change dump restored into separate schema and contents verified. |

SQLite context-manager lifecycle checked against Python 3.13 documentation https://docs.python.org/3.13/library/sqlite3.html; explicit closure after transaction. Controlled intentionally defective baseline examples are regression negative controls, not production application defects. Corrections in synthetic fixtures only; no canonical guidance defect established by these tests.

## Reproduction

Run the existing contributor Python 3.13 environment:
```sh
python -m unittest discover -s tests/phase04 -p "test_r04_targets.py" -v
```
Optional local checks require the existing inspected installed runtime versions (not mandatory dependencies):
```sh
python tests/r04/optional_targets.py
node tests/r04/node_target.cjs
```
Optional Linux-only engine checks require preinstalled server/client tools, non-root disposable environment and private Unix socket directory:
```sh
bash tests/r04/engine_targets.sh postgresql
bash tests/r04/engine_targets.sh mysql
```
Never use real credentials or production endpoints. No privileged setup. Missing binaries result in NOT RUN; execution error is not PASS. Raw structured output and exact commit evidence retained.

## Residual gates

Nine assertions have no target evidence: Next.js router/title/announcement (FA-12 twice), actual hydration (FE-10), GraphQL field authorization (API-09), Riverpod version, Flutter physical frame profiling, Dart isolate behavior, web plugin compatibility, Provider ownership (FL-05/15/16/18/22). Six partial assertions need exact diff/review, React 17, real service metrics or actual queue/broker evidence. The original applications were not supplied. No acquisition of unreviewed SDK/dependencies; no false equivalence. R04 integrity tests verify mapping without changing prior results; historical R03 readiness guard corrected to permit scoped target work while keeping gate HOLD. Final candidate 595327e6a61469765779c26809ddac0c2fdc00c0, run 49695008681: validate (ubuntu-latest) job 153077944130: 154 PASS/0 expected skips (16.242s); validate (windows-latest) job 153077944415: 152 PASS/2 expected skips (16.26s); validate (macos-latest) job 153077944424: 153 PASS/1 expected skips (50.803s). 459 passes, 3 expected skips in 3/3 successful verified runners. Full final matrix reconciled. Both new integrity tests verified in completed successful runner logs. Run 49694205076 (7d4a907): validate (windows-latest): 150 PASS/2 skip; validate (ubuntu-latest): 152 PASS/0 skip; validate (macos-latest): 151 PASS/1 skip. Run 49694474941 (f3d4356): Ubuntu 152 PASS, Windows 150 PASS/2 skips, macOS 151 PASS/1 skip (47.970s, job 153076149577); 453 passes, three expected skips, zero failures. All three exact logs reconciled. R05 scoped security work delivered; see [R05 report](r05-verification.md); applicable unresolved runtime evidence carries forward. Specialist/independent, validated dependencies, rights and release gates remain HOLD. NO-GO.
