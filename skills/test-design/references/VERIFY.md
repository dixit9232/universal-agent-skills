# Test evidence and review

For each check, capture ID, requirement, layer, inputs, expected outcome, actual outcome, environment/version, exact command, status and evidence location. Count scheduled, executed, passed, failed and skipped separately; parameterized subcases may not be counted as distinct test methods. A skipped check is not a pass. If runner returns zero tests, do not claim meaningful success.

Reproduction: establish baseline, select failing test where practical, patch within authority, re-run targeted and related tests. Preserve prior failure evidence. If flaky, record repeat behavior and investigate root cause; no unlimited retries. Use synthetic data, no secrets, cleanup disposable state.

Example collaboration: task-planning defines acceptance for account edits, secure-coding specifies owner-denial invariant, test-design implements authorized synthetic tests, frontend-accessibility evaluates relevant web form interactions. No automatic invocation or scope expansion.

Independent review checks oracle quality, mutation safety, relevant negative cases and reproducibility. No real target runner/host supplied for this draft; all labeled behavior cases remain NOT RUN.
