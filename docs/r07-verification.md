# R07 — Concise guidance and measurement

Date: 2026-12-19. Baseline 10c32db63b292897a2c78b085a481cd722f019c8. ADR 0012 manual-first scope. Maintainer-side measurements and structural checks only. No tokenizer result, host behavior, independent review, skill promotion or release acceptance is claimed.

## Measured scope

[r07-metrics.json](r07-metrics.json) records actual bytes, lines and SHA-256 values for the 53 agent-facing canonical skill Markdown files: 12 main `SKILL.md` files and 41 reference files. Metadata, tests, documentation and evaluation fixtures are outside this measurement scope.

| Metric | Observed value |
|---|---:|
| Markdown files | 53 |
| Main skill files | 12 |
| Reference files | 41 |
| Total bytes | 161,822 |
| Total lines | 1,236 |
| Main skill bytes | 55,157 |
| Main skill lines | 470 |
| Largest main skill | 7,027 bytes / 56 lines (`frontend-accessibility`) |
| Main skill files over 250 lines | 0 |

The longest main skill is far below the 250-line project limit. No main skill exceeds 56 lines. No guidance edit was made because the measurements do not show a length defect. Earlier R02 content changes remain intact.

## Tokens and behavior

Token counts are **NOT RUN**. No verified tokenizer is installed or approved as a project dependency. Word counts are not substituted for tokens. No agent latency, context-efficiency, activation-accuracy or other behavioral measurement is claimed. The summary and every file row keep `tokens` at `NOT RUN`.

## Raw and parsed Markdown checks

The 53 files were examined as raw UTF-8 Markdown and parsed with the existing pinned `markdown-it-py` 4.2.0 CommonMark parser. Observed structure: each file has exactly one H1, no skipped heading levels, no raw HTML and no image without alt text. All files use final newlines. The validator already checks local links and raw HTML; this pass adds a scoped structure check. It is not a rendered visual review, screen-reader test or independent accessibility audit.

## Executed checks

Local checks used an isolated Python 3.12.3 environment with exact `requirements.lock` versions. This is not the declared Python 3.13 contributor runtime and not the hash-qualified cross-platform wheel set. Exact-candidate CI for R07 is **NOT RUN**.

- `python -m unittest tests.phase04.test_r07_guidance -v`: 4 tests PASS in 0.077s.
- `python -m unittest discover -s tests/phase04 -p "test_*.py" -v`: 172 tests PASS in 34.444s.
- Style check, Python compile, `tools.uas validate`, `tools.uas check-registry` and `git diff --check`: PASS.

The full suite result is recorded in [the consolidated ledger](phase12-test-ledger.md). Independent review remains **NOT RUN**; the release decision remains **NO-GO**. R08 is next.
