---
name: flutter-engineering
description: "Implement maintainable Flutter and Dart features across mobile and supported web/desktop targets, including architecture, Bloc/Cubit, Riverpod or Provider state, navigation, networking, offline data, security, accessibility, localization, native integration and testing. Not for native-only or unrelated web tasks."
---
# Flutter Engineering

Development draft v0.1.0. Advisory guidance, not independent acceptance, runtime certification or permission grant.

## Scope and dependency contract

Own Flutter/Dart feature implementation and relevant platform adapters. Required dependency test-design; use for unit, widget and integration strategy. It is a draft, not validated closure or automatic invocation. Missing required package blocks dependency-complete work. Native-only code, backend changes, cloud configuration and publication are separate scopes.

## Context and architecture

Inspect actual Flutter/Dart version/channel, pubspec and lock, existing architecture, state ownership, routing, platform targets and plugins, API/auth contract, design tokens, localization and test setup. Preserve existing conventions. Use feature-oriented separation of presentation, application/domain where needed, repository and data source adapters; inject dependencies, keep business logic testable and avoid speculative layers. Do not migrate Bloc/Cubit, Riverpod or Provider simply for preference.

## Decision workflow

1. Define user journey and typed state: loading, data, empty, error, retry, offline/stale and pending writes as relevant. Keep single source of truth and immutable state; make transitions explicit. Select local widget state for transient UI, existing feature controller for shared/business state. See [architecture and state guide](references/GUIDE.md).
2. Keep builds pure, separate one-time effects from render, use version-matched Bloc/Cubit listeners/selectors, Riverpod lifecycle or Provider read/watch/select as appropriate. Dispose only owned controllers/subscriptions; guard async context with mounted and prevent stale completions. Do not assume Future cancellation.
3. Implement validated networking with bounded deadlines, safe retries only under contract, cancellation/stale guards, explicit DTO mapping and error handling. Offline repository defines source of truth, durable outbox only if warranted, conflict/retry/deduplication and user/account partitioning. See [data and security](references/DATA.md).
4. Preserve server authorization; do not embed admin credentials, hardcode secrets or disable TLS. Use reviewed platform secure storage for sensitive material; ordinary preferences are not secret storage. For Firebase use actual SDK/project, least privilege rules, synthetic emulator tests and separate IAM/admin boundaries.
5. Build responsive adaptive UI with constraints, themes, semantics, touch/keyboard focus, text scaling, locale/RTL and accessible errors. Respect navigation/deep links/back and lifecycle. For native integration verify plugin support, channel contract, errors, permissions and platform thread constraints.
6. Measure performance on representative target: mobile physical device profile/release as appropriate, web browser tools, desktop target. Separate build/layout/raster/memory/network costs; optimize observed bottleneck, lazy lists and scoped rebuilds. Isolates for measured CPU work when supported; async alone is not CPU parallelism. See [platform and performance](references/PLATFORM.md).
7. Apply test-design and run available analyzer, unit/widget/integration and actual platform checks in authorized environment. Record exact SDK/device/build mode, actual results, gaps, dependency hold and safe rollout/recovery. See [verification](references/VERIFY.md).

## Recovery and examples

If SDK or state-library major unknown, inspect lock and version-matched APIs; do not guess. After await, verify lifecycle and request identity before UI or state update; mounted alone does not prevent stale data. For offline retries, preserve pending intent and handle server conflicts, never silently discard user changes. For platform error, present supported fallback rather than requesting all permissions. If profile target unavailable, mark performance NOT RUN.

Correct: repository maps network/local results to explicit immutable state, widget renders and one-time listener navigates; test stale response, error/retry and disposal. Incorrect: start network request from every build, store token in plain preferences, or claim 60 FPS from debug emulator.

## Definition of done

Scoped feature, version-aware architecture, security and lifecycle invariants, responsive/accessibility/localization evidence where applicable, actual tests or NOT RUN, no unapproved cloud/store actions. Test Design remains draft; independent acceptance HOLD.

Source basis: [sources](references/SOURCES.md). Labeled [evaluation cases](tests/cases.json) are expected assertions, not executed results.
