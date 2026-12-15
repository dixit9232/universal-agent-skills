# Phase 11 — Reproducible development demonstration

Status: **structural demonstration only; native demonstration NOT RUN**. Do not present as a production release, certified host integration, benchmark, or before/after skill-effectiveness result.

## Verified evidence

Exact Phase 10 candidate: `8428fe44127d5d18044ed2a52a70a998b31de881`. [GitHub Actions run 49523849964](https://github.com/dixit9232/universal-agent-skills/actions/runs/49523849964), verified from original job logs on 2026-12-15.

| Platform | Job ID | Passed | Expected skips | Test runtime |
|---|---:|---:|---:|---:|
| Ubuntu | 152470132870 | 132 | 0 | 20.622 s |
| Windows | 152470132104 | 131 | 1 | 23.813 s |
| macOS | 152470132997 | 131 | 1 | 23.423 s |

394 passes, two case-insensitive filesystem skips, zero failures out of 396 executions. All three runners reported 12 canonical skills and zero warnings. These are automated structural test counts, not behavioral outcomes, performance benchmarks or unique test counts summed across releases.

## Reproduction script for a fresh trusted checkout

Use a separate disposable checkout, not an existing worktree with user changes. Verify the candidate revision and dependencies before any execution. Use Python 3.13 and the documented isolated environment, with reviewed wheels acquired separately as needed. See [developer checks](developer-checks.md) and [quickstart](quickstart.md). No need to install any agent skill globally or supply model credentials for this demonstration.

```sh
git rev-parse HEAD
python -m pip check
python -m tools.check_style
python -m tools.uas validate
python -m unittest discover -s tests/phase04 -p "test_*.py" -v
python -m tools.uas check-registry
```

For the exact historical comparison, use the candidate above in a fresh checkout and compare with its own CI logs. Subsequent commits may change the test suite and require their own evidence. Demonstrate the [educational fixture](../tests/fixtures/skills/valid/fixture-review/SKILL.md), not an installed or validated production skill. Show the [release checklist](release-checklist.md) at the end to make the distinction explicit.

## Future native demonstration — blocked

Follow the [behavioral protocol](phase09-evaluation.md) and [Batch A handoff](phase09-batch-a.md). A later recording must show the exact host/model/version, safe isolated inputs, actual discovery and activation, expected and observed outcomes, independent review and permission restrictions. Keep controller data and rubric outside the subject workspace. Do not expose credentials, real customer data or private logs. Show unsuccessful runs and limitations as applicable. No recording or native host trial was performed in this phase. Refresh all counts against the exact approved revision before using this material externally.
