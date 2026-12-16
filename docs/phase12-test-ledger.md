# Phase 12 — Consolidated qualification ledger

Date: 2026-12-15. Historical results below attach to exact commits, never cumulative unique checks or production behavior.

| Scope | Exact candidate | Run | Evidence |
|---|---|---|---|
| Phase 05 Batch C retry | 7e1d8ae | 49512081848 | 187 passed, 2 expected skips, 0 failed |
| Phase 09.3 | 29c5e15 | 49521263008 | 376 passed, 2 expected skips |
| Phase 09.4 | 12c2868 | 49522073560 | 385 passed, 2 expected skips |
| Phase 10 | 8428fe4 | 49523849964 | 394 passed, 2 expected skips |
| Phase 11 | 9099f0d | 49525294968 | 394 passed, 2 expected skips |
| Recovery and reference | 40d764b | 49557754883 | Recovery PASS 227 files, restored 132 tests; upstream PASS 12/12 |
| Phase 04 exact macOS retry | 8c70e91 | 49507442702 | 124 passes, 2 expected skips, zero failures |
| Corrected recovery candidate structural | 40d764b | 49557754909 | 394 passes, 2 expected skips, zero failures |
| Final stabilization structural | 2ebcc29 | 49558744785 | 400 passes, 2 expected skips, zero failures; both isolation regressions passed on all runners |
| Final stabilization extended | 2ebcc29 | 49558744850 | 232 files restored, 134 tests passed; upstream 12/12; benchmark recorded below |

[Recovery manifest](phase12-recovery-manifest.json) is the original actual drill result. See [project state](project-state.md) for additional historical milestones and [Phase 09 qualification](phase09-qualification.md) for dated dependency evidence (12/12 public advisory queries; 36 exact wheel observations and 16 hashes).

| Mandatory remaining gate | State |
|---|---|
| Independent G03–G09 and specialist secure-coding reviews | NOT RUN/HOLD |
| Manual assisted scenario evidence | 0/170 cases; actual applicable target checks NOT RUN |
| Actual native behavioral evidence (optional integration) | 0/170 cases; 0/483 sessions; no host claims |
| Mandatory dependency closure | 0/7 validated |
| Applicable target application/browser/AT/API/DB/backend/Flutter | NOT RUN |
| Native host compatibility (only for claimed integration) | NOT RUN |
| Native compiled notices, source rights and independent authenticity | HOLD |
| Context efficiency and native performance | NOT RUN |
| Approved release scope, archive, final G10 and publication | NO-GO |

No model credentials or host runtime available in this chat environment; no actual agent runs, review sign-off, release or deployment. No gate waiver. See [continuity](phase12-continuity.md) and [release checklist](release-checklist.md).

## Reconciled on 2026-12-16 (exact logs)

Final candidate 2ebcc29e98a0478afcc53b3e331a45e54b8ef100, run 49558744785: Ubuntu job 152592311838 134 PASS/17.389s; Windows 152592312255 133 PASS/1 expected skip/20.801s; macOS 152592312489 133 PASS/1 expected skip/8.832s. Extended run 49558744850: reference job 152592312570 12/12 PASS against pinned upstream; recovery job 152592312608 restored 232 files/1,478,709 bytes, 134 PASS/11.733s; see [final recovery manifest](phase12-final-recovery-manifest.json). Benchmark job 152592311953 Linux x86_64, Python 3.13.18, four logical CPUs. Actual 12 skills samples seconds [1.924392,1.861443,1.861334,1.859128,1.864399], median 1.861443, nearest-rank p95 1.924392. Synthetic 100 samples [2.863231,2.874815,2.87716,2.885503,2.853043], median 2.874815, p95 2.885503 (target <=5 met). Synthetic 1000 samples [28.013413,28.22817,27.959387], median 28.013413, p95 28.22817. Limited in-process calibration, not peak RSS, cold/warm characterization, agent latency or context benchmark. Native plan preserved under [R01 scope](r01-qualification.md).

## R01/R02 follow-up (2026-12-16)

R01 exact candidate 468125e, run 49687774503: 409 passes, two expected filesystem skips, zero failures out of 411 scheduled; all three runners SUCCESS. R02 controlled local Git helper check PASS, 12 maintainer reviews delivered; [R02 report](r02-review.md). Exact R02 candidate 8d4d5e23673f737ae813758f40a937fbbe5a473c, CI 49688960428: Ubuntu job 153057436440 140 PASS (20.580s); Windows job 153057435528 138 PASS/2 expected skips (19.624s); macOS job 153057436175 139 PASS/1 expected skip (18.893s). All three SUCCESS; 417 passes, three expected skips, zero failures out of 420 scheduled executions. Original checkout SHA and logs verified on all three runners. Both new inventory/findings methods passed everywhere; POSIX Git helper regression passed on Ubuntu and macOS and was intentionally skipped on Windows. Case-sensitive collision check skipped on case-insensitive Windows/macOS filesystems. Assisted cases and independent reviews remain zero; native integration remains optional and unclaimed.
## R03 assisted qualification (2026-12-16)

[Response evidence](r03-verification.md): 170/170 responses, 140 text matches/30 partial, 232/267 assertions text-supported, 35 NOT RUN; 189 failure conditions assessed in text only. Zero actual target/native/independent runs. Historical R01/R02 counts above remain scoped to those milestones. Exact candidate a0d0729d585ee7a6646d54bc462134a38eabd819, CI 49693248844: Ubuntu job 153072054038 143 PASS (20.644s); Windows job 153072054532 141 PASS/2 expected skips (24.579s); macOS job 153072054610 142 PASS/1 expected skip (16.364s). All three SUCCESS: 426 passing executions, 3 expected skips, zero failures of 429 scheduled; checkout SHA and all three new evidence methods verified in original logs on every runner. Windows POSIX helper and Windows/macOS case-collision skips expected.

## R04 target qualification (2026-12-16)

[Actual evidence](r04-verification.md): local JWT, browser and Node PASS; installed PostgreSQL/MySQL both PASS run 49694474874. Nine new executable standard-library methods PASS on Ubuntu and Windows at 7d4a907; macOS pending, initial CI 49694205076. All 35 missing R03 assertions mapped; 20 scoped, 6 partial, 9 NOT RUN. No original application or independent acceptance. Final candidate 595327e6a61469765779c26809ddac0c2fdc00c0, run 49695008681: validate (ubuntu-latest) job 153077944130: 154 PASS/0 expected skips (16.242s); validate (windows-latest) job 153077944415: 152 PASS/2 expected skips (16.26s); validate (macos-latest) job 153077944424: 153 PASS/1 expected skips (50.803s). 459 passes, 3 expected skips in 3/3 successful verified runners. Full final matrix reconciled. Both new integrity tests verified in completed successful runner logs. Run 49694205076 (7d4a907): validate (windows-latest): 150 PASS/2 skip; validate (ubuntu-latest): 152 PASS/0 skip; validate (macos-latest): 151 PASS/1 skip. Run 49694474941 (f3d4356): Ubuntu 152 PASS, Windows 150 PASS/2 skips, macOS 151 PASS/1 skip (47.970s, job 153076149577); 453 passes, three expected skips, zero failures. All three exact logs reconciled.

## R05 security qualification (2026-12-16)

[R05 verification](r05-verification.md) and [raw observations](r05-security-evidence.json): ten new methods, 164 total. Initial candidate 168ae27 failed excessive JSON nesting test; corrected bd68596 structural run 49775624493 Ubuntu 164 PASS, Windows 162 PASS/2 skips, macOS queued. Fresh advisory run 49775624370 PASS seven tests, 12 pins complete, zero listed/yanked/incomplete. Normal CI hash-enforced using observed lock; independent authenticity and specialist acceptance HOLD.
