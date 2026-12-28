# Quickstart — development review only

Version 0.0.1-dev. No released or validated skill and no certified native host. Do not install the full draft library into a real project or personal global scope as a release.

## Preview local installer

See [installer guide](installer.md). The preview is local and offline, copies only `SKILL.md` and `references/`, requires `--include-drafts` while skills are draft, and records ownership in `.uas/install-state.json`. It does not publish, promote or certify host behavior. Use a disposable project for evaluation.

## Read the educational example

Open [fixture-review](../tests/fixtures/skills/valid/fixture-review/SKILL.md) and its [reference](../tests/fixtures/skills/valid/fixture-review/references/REVIEW.md). This example is outside the canonical skill catalog. Read Markdown in a trusted checkout; no Python or model API is needed for reading. Guidance is advisory and grants no tool permissions.

## Contributor validation

Use an isolated Python 3.13 environment from an exact, reviewed Git revision. See [developer checks](developer-checks.md) for prerequisites and platform-specific activation, and the [README](../README.md) for installation. In an environment where the pinned dependencies are already installed:

```sh
python -m pip check
python -m tools.check_style
python -m tools.uas validate
python -m unittest discover -s tests/phase04 -p "test_*.py" -v
python -m tools.uas check-registry
```

These checks inspect structural contracts, not live agent behavior. Registry generation is a separate explicit operation, not required for check-only review. For offline installation, acquire trusted wheels separately; use the observed hash allowlist only on the recorded platform/interpreter selections and verify independent provenance before production use.

## Optional isolated native trial

Follow [compatibility evidence](phase08-compatibility.md) and [manual lifecycle](phase08-lifecycle.md). Verify the exact installed host, project scope, permissions and discovery paths. Start with the educational fixture in a disposable trusted workspace; no native activation is currently certified. For real behavioral evaluation follow [evaluation protocol](phase09-evaluation.md) and [Batch A setup](phase09-batch-a.md). Do not expose the evaluation rubric to the subject.

See [troubleshooting](troubleshooting.md) and [release checklist](release-checklist.md). No public release is authorized by these instructions.
