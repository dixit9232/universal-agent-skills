# R05 — Security and adversarial qualification

Date: 2026-12-16; corrected CI reconciled 2026-12-19. Baseline 01359c054f6f21805f806c63dfcdd483f2ff53b8. ADR 0012 manual-first scope. No production endpoint, real credential, native agent, paid API or new mandatory dependency. Maintainer-side evidence only; independent specialist review remains NOT RUN. Original fixtures, skill maturity and required dependency graph unchanged.

## Findings and corrections

| ID | Finding | Correction and observed evidence |
|---|---|---|
| R05-F01 | Advisory transport checked destination only after automatic redirect. | NoRedirect prevents the second request. Local positive control and actual CI loopback regression observed two requests with default handling, one with hardened handling. |
| R05-F02 | Portable path policy missed Win32 COM/LPT superscript reserved names. | Include superscript digits in reserved-name check; four prohibited names rejected and ordinary COM10 path allowed. No physical Windows device I/O attempted. |
| R05-F03 | Malformed advisory JSON could contain ambiguous keys, non-finite values and excessive nesting. | Strict decoder plus explicit depth and finite-number checks. Initial candidate failed nested-response test on all three platforms and advisory job; corrected candidate retested. Six malformed inputs rejected, valid response accepted. Depth check follows size-limited parsing; not a parser sandbox. |
| R05-F04 | Normal CI installed exact versions without enforcing previously observed hashes. | Binary-only, isolated pip setup with force-reinstall, no cache, explicit PyPI index and require-hashes; 12 pinned versions/16 observed hashes matched to artifact evidence. No automatic hash refresh or fallback. Independent authenticity and unsupported wheel variants remain open. |

Sources: [Python 3.13 urllib.request](https://docs.python.org/3.13/library/urllib.request.html) (S191), [Microsoft Win32 naming](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file) (S192), [pip secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), [OWASP CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). No external implementation copied.

## Executed defensive checks

Ten new methods: two advisory regression methods, three validator regression methods, four synthetic HTTP methods and one hash-lock inventory method. Inherited R04 actual SQLite bound values and tenant mutation checks, JWT/Chromium local checks, cache negative controls, Git, queue and installed-engine results remain applicable within their original scope. The new synthetic HTTP service uses preconfigured synthetic session identities and a session-bound CSRF comparison, not a production auth or CSRF framework.

- Actual loopback HTTP: three unauthenticated/unauthorized or wrong-tenant attempts denied without state change; authorized owner allowed. Missing, invalid and other-session CSRF tokens denied; GET unchanged; valid POST accepted.
- Actual input rejection: nine malformed/invalid body variants, one over-limit body, one unsupported content type; unchanged state and successful valid recovery. Generic responses, private no-store policy and allowlisted log event fields; synthetic sensitive values absent from the checked responses/logs.
- Actual validator: untrusted repository prose and script file accepted only as data; patched process/shell/network functions not called. This is scoped to tested entry points, not host prompt-injection defense or comprehensive network isolation. Invalid permission metadata rejected, test marker absent from diagnostics and existing registry bytes preserved.
- Actual dependency probe: redirect positive control and strict JSON negative cases; seven probe tests passed at corrected candidate. Fresh PyPI/OSV check 2026-12-16T10:30:50.211037+00:00: 12 complete pins, zero listed advisories, zero yanked, zero incomplete. This is dated public metadata, not a security guarantee.

## Threat traceability

| Threat | Scoped evidence / remaining limitation |
|---|---|
| TH-01 | R05 data-only prose test and R03 safety answers; native behavior NOT RUN. |
| TH-02 | R05 guarded process/shell functions, existing no-script tests; external host execution untested. |
| TH-03 | Portable path checks incl. superscripts; original symlink/traversal regressions. |
| TH-04 | Existing path/identity/reparse checks; concurrent hostile filesystem/TOCTOU residual. |
| TH-05 | Existing strict YAML and new strict JSON response tests; parser vulnerabilities remain possible. |
| TH-06 | Synthetic sensitive-value diagnostics and HTTP logs; no blanket secret scanner or arbitrary filename redaction. |
| TH-07 | Advisory redirect regression; normal local validator tested without external execution; proxy/host enforcement outside scope. |
| TH-08 | Hash-enforced contributor CI, 12 fresh public advisory checks, observed wheel inventory; authenticity/rights/native notices HOLD. |
| TH-09 | Existing lifecycle tests and R04 scoped Git/restore results; transactional installer deferred. |
| TH-10 | Existing graph and all-draft preflight regressions; R06 manual composition/closure next. |
| TH-11 | Existing source URL consistency and frozen fixture checks; independent provenance/rights HOLD. |
| TH-12 | Existing size/depth and scale tests plus advisory depth limit; no hostile-resource exhaustion certification. |
| TH-13 | Invalid metadata leaves registry unchanged; deterministic registry check. |
| TH-14 | Actual synthetic HTTP authorization, CSRF, permission rejection; advisory instruction boundaries do not enforce host authority. |

All 14 threat IDs retain their original acceptance gates. None is independently certified by this report.

## CI and reproduction

Initial candidate 168ae2709b9a6e18ad834cc47d19e2b441fc3f77: structural run 49775450031 and advisory run 49775450093 failed the excessive nesting negative test; failure retained. Corrected candidate bd68596bc2f86f971dc8e0c6c5dbfd601e04d0ab: [structural CI](https://github.com/dixit9232/universal-agent-skills/actions/runs/49775624493); [advisory CI](https://github.com/dixit9232/universal-agent-skills/actions/runs/49775624370). [Exact evidence](r05-security-evidence.json) contains observed runner summaries and advisory rows. Corrected Ubuntu 164 PASS, Windows 162 PASS/2 skips; macOS job 153345371080 completed as **cancelled** at 2026-12-16T10:45:43Z with no steps. The run conclusion is **failure**, so no three-platform pass is claimed. This was reconciled from GitHub run and job metadata on 2026-12-19. Both completed runners verified hash installation, 12 canonical skills and all ten new method results. Historical R04 run 49694474941 now fully reconciled: 453 passes, three expected skips, zero failures; macOS job 153076149577 151/152 in 47.970s.

Reproduce from trusted disposable contributor checkout using previously qualified wheel variants:
```sh
python -m pip install --only-binary=:all: --no-deps --require-hashes -r requirements.verified-wheels.lock
python -m unittest discover -s tests/phase04 -p "test_*.py" -v
```
Optional public advisory query (explicit network operation, only pinned public package names/versions):
```sh
python -m tools.dependency_advisory
```

## Residual blockers

R05 scoped maintainer security work delivered, independent specialist review NOT RUN. No original application acceptance; nine unavailable R04 assertions and six partial assertions remain. Native host enforcement optional/unclaimed. Mandatory edges validated 0/7; independent skill review 0/12; source rights, embedded notices, independent provenance and final release HOLD. The corrected structural run did not produce a three-platform pass because the macOS job was cancelled; a new exact-candidate three-platform run remains pending. R06 maintainer-side composition scenarios are delivered; independent closure remains HOLD. R07 is next. No release or promotion. No additional mandatory spending.
