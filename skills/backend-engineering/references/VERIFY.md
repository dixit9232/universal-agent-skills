# Backend verification

Use required API Design and Test Design. Map acceptance to actual behavior and state. In a disposable environment, check pure rules, allowed and denied synthetic identities/tenant objects, invalid data and safe error mapping, actual DB constraints/rollback/concurrency, API contract compatibility, duplicate command and job delivery, dependency timeout/cancel, queue publication and recovery, cache isolation/invalidation, limits, graceful shutdown and log redaction where relevant. Mock external services with explicit contract; mocks do not prove database durability or authorization at an actual deployed boundary.

Use installed project commands only (examples: node --test if supported, php artisan test if configured, python -m pytest if installed). Check lint/type/static analysis, integration suite, exact runtime/framework/driver versions, and actual synthetic data cleanup. Record comparable measured baseline for performance; no live traffic/load or production mutation. Explicitly report blocked tests, actual command, environment, expected/actual, PASS/FAIL/NOT RUN/N/A, source revision and risk.

All labeled behavior cases and example snippets NOT RUN. CI validates skill package structure, not a backend service. Required API Design and Test Design and transitive Secure Coding remain unvalidated; specialist and independent gates remain HOLD.
