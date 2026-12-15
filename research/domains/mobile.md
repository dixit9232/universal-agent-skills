# P12 — Flutter Engineering domain research

Checked 2026-12-15. Scope applications.mobile: Implement maintainable Flutter and Dart features. Documentary evidence; actual target project and installed versions unknown. Flutter and paired Dart SDK from official archive, actual stable/beta channel and project SDK constraints; Bloc/Cubit, Riverpod and Provider publisher docs match installed lockfile; platform and Firebase documentation living. Verify Android/iOS/web/desktop target and toolchains individually; no SDK upgrade or platform compatibility claim.

| ID | Source | Version and supported claim | Reuse |
|---|---|---|---|
| S120 | [Guide to app architecture](https://docs.flutter.dev/app-architecture/guide) | Living guide; Separate UI and data responsibilities; repositories and view models; domain layer when justified. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S121 | [Architecture recommendations](https://docs.flutter.dev/app-architecture/recommendations) | Living guide; Testable separation, immutable models, dependency injection and routing choices. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S122 | [Offline-first support](https://docs.flutter.dev/app-architecture/design-patterns/offline-first) | Living guide; Repositories coordinate local/remote data and explicit synchronization policies. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S123 | [Concurrency](https://dart.dev/language/concurrency) | Living guide; Async I/O is not automatic parallel CPU work; isolates have separate state. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S124 | [BuildContext.mounted](https://api.flutter.dev/flutter/widgets/BuildContext/mounted.html) | SDK API reference; verify supported SDK; Use context only while mounted, including after async gaps. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S125 | [flutter_bloc package](https://pub.dev/packages/flutter_bloc) | Package publisher documentation; match lockfile; BlocBuilder renders, BlocListener handles effects, selectors restrict rebuilds. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S126 | [Automatic disposal](https://riverpod.dev/docs/concepts2/auto_dispose) | Current guide; APIs differ by major; Manage provider lifecycle, disposal and owned resources. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S127 | [provider package](https://pub.dev/packages/provider) | Package publisher documentation; match lockfile; Choose read/watch/select according to dependency and rebuild requirements. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S128 | [Performance best practices](https://docs.flutter.dev/perf/best-practices) | Living guide; Reduce unnecessary rebuilds, layout/paint cost and expensive operations based on measurement. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S129 | [Performance profiling](https://docs.flutter.dev/perf/ui-performance) | Living guide; Profile mobile on representative physical devices; debug performance is not release evidence. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S130 | [Testing overview](https://docs.flutter.dev/testing/overview) | Living guide; Combine unit, widget and integration checks appropriate to risks. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S131 | [Accessibility](https://docs.flutter.dev/ui/accessibility) | Living guide; Use semantics, accessible interactions and platform assistive technology. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S132 | [Internationalizing Flutter apps](https://docs.flutter.dev/ui/internationalization) | Living guide; Use localization resources, locale-specific formatting and directional layout. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S133 | [Navigation and routing](https://docs.flutter.dev/ui/navigation) | Living guide; Choose existing navigation strategy; handle deep links and platform back behavior. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S134 | [Platform channels](https://docs.flutter.dev/platform-integration/platform-channels) | Living guide; Define typed platform boundaries and handle platform errors/thread constraints. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S135 | [Networking](https://docs.flutter.dev/data-and-backend/networking) | Living guide; Use explicit networking and response handling; inspect platform restrictions. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S136 | [Android Keystore](https://developer.android.com/privacy-and-security/keystore) | Living platform reference; Protect cryptographic key material with platform-backed mechanisms where supported. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S137 | [Keychain services](https://developer.apple.com/documentation/security/keychain-services) | Living platform reference; Use platform credential storage and appropriate access properties. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S138 | [Flutter setup](https://firebase.google.com/docs/flutter/setup) | Living guide; Configure SDK per platform and authorized environment; no embedded admin credentials. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S139 | [Security checklist](https://firebase.google.com/support/guides/security-checklist) | Living guide; Separate Authentication, authorization rules/IAM and App Check; test rules locally. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S140 | [Security Rules emulator tests](https://firebase.google.com/docs/rules/unit-tests) | Living guide; Verify allowed/denied cases in local emulator with synthetic identities. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S141 | [Android release](https://docs.flutter.dev/deployment/android) | Living guide; Distinguish debug artifacts and signed release bundle; verify actual SDK/signing requirements. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S142 | [iOS release](https://docs.flutter.dev/deployment/ios) | Living guide; iOS archive, signing and provisioning require target-specific toolchain. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S143 | [Supported deployment platforms](https://docs.flutter.dev/reference/supported-platforms) | Living support matrix; match installed SDK; Platform support varies by SDK, OS and architecture. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S144 | [SDK archive](https://docs.flutter.dev/install/archive?tab=macos) | Living release archive; Identify exact Flutter and paired Dart release; pin project toolchain. | Reference only; original guidance and examples; verify upstream license before further reuse |
| S53 | [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Living guidance; Deny by default, least privilege, server-side authorization for every relevant request. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S58 | [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) | Living guidance; Manage secret access, rotation and lifecycle without hardcoded credentials. | Reference only; check upstream terms (Cheat Sheet Series CC BY-SA 4.0); no upstream text or code reproduced |
| S66 | [Dart DevTools](https://dart.dev/tools/dart-devtools) | Living documentation; Debugger and performance tools for Dart and Flutter; verify SDK and target support. | Reference only; independently authored guidance and examples; verify upstream terms before copying |
| S88 | [HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | RFC 9110, June 2022; Method semantics, conditional requests, status codes and idempotence; non-idempotent retries require care. | Reference only; original guidance and examples; verify upstream license before additional reuse |

## Architecture and stack research

S120/S121 recommend separating UI and data responsibilities; add domain use cases only when complexity or shared rules warrants. Feature folders are optional; follow project naming. Example structure: feature presentation widgets + controller/view model; domain entities/use cases if useful; repository contract; data repository implementation + local/remote services; composition root injects dependencies. Domain does not require Flutter widgets or network clients. DTOs map explicitly to domain and UI state; handle malformed/missing fields rather than unsafe casts. Keep provider ownership and lifetimes clear.

| Existing approach | Appropriate use | Lifecycle and effects |
|---|---|---|
| StatefulWidget / ValueNotifier | Local transient UI | Dispose owned controllers/notifiers; no I/O in build |
| Cubit | Explicit method-driven feature state | Immutable emitted state; close owned Cubit; listener for navigation/snackbar |
| Bloc | Event-driven feature with explicit transition/concurrency needs | Verify installed event transformer behavior; don't assume sequential handling |
| Riverpod | Scoped dependencies and feature state, async providers | Version-matched provider lifecycle, ref.onDispose for owned resources, avoid unintended keep-alive |
| Provider | Existing ChangeNotifier/dependency injection | watch/select for render, read for event handlers; correct create/value ownership |

S125 Flutter Bloc/Cubit widgets, S126 Riverpod auto disposal, S127 Provider package. Use installed major, not latest examples blindly. Do not add multiple state systems unnecessarily. In Bloc keep builders pure, listeners for effects and selectors for narrow immutable slices; in Riverpod handle loading/error and invalidate only intended providers; in Provider notify only meaningful changes and scope selectors. No global singleton holding user-specific data without account reset.

Illustrative Dart controller lifecycle pattern (not target-tested):

~~~dart
class SearchControllerExample {
  SearchControllerExample(this.repository, this.publish);
  final SearchRepository repository;
  final void Function(SearchState) publish;
  int _generation = 0;
  bool _disposed = false;

  Future<void> search(String query) async {
    if (_disposed) return;
    final generation = ++_generation;
    publish(SearchState.loading());
    try {
      final items = await repository.search(query);
      if (!_disposed && generation == _generation) {
        publish(SearchState.data(items));
      }
    } catch (_) {
      if (!_disposed && generation == _generation) {
        publish(SearchState.failure());
      }
    }
  }

  void dispose() {
    _disposed = true;
    _generation++;
  }
}
~~~

SearchRepository/SearchState are illustrative project interfaces, not supplied implementation. Adapt to existing state package; actual cancellation, resource cleanup, typed failures, stack capture/redaction and immutable state needed. Generation guard ignores stale completion, not cancellation. S124 context.mounted: before using context after async gap, check lifecycle; do not retain context in repository. For older SDK use appropriate State.mounted/context scope. S123 async concurrency: use isolates for supported measured CPU tasks, not every network call; communicate immutable/transferable data and profile overhead.

## Networking and security research

Use S122/S135 and actual API contract (S88). Map status, timeout, malformed response, unauthorized and connectivity failures to recoverable typed state. Bound response size and pagination; avoid indefinite retries. Reuse authenticated client scoped to user, serialize refresh where appropriate, clear auth/cache on account change, never log raw tokens. Treat connectivity indicators as hints, not proof of internet/server reachability. Cancellation depends on client API; stale completion guard required. Do not assume cancelling client request reverses server mutation.

Offline-first decision: repository owns read/write policy. Choose local-first, remote-first with cached fallback, or explicitly online-only per data criticality. Persist version/timestamp and freshness, show stale/pending status, partition cache by account/tenant, handle migration and logout deletion requirements. For durable offline writes define operation ID, ordering, replay, bounded backoff, deduplication contract, conflict resolution (server version/precondition or domain merge), retry visibility and permanent failure. Do not overwrite newer server data silently or claim exactly-once. Avoid queuing sensitive mutations without explicit product/security approval. Test airplane mode, app kill/restart, reconnect, account switch, concurrent edits and storage failure.

Security: treat device/client as untrusted; enforce authorization server-side, no admin/service-account secrets, no insecure TLS overrides. Use vetted version-matched platform secure storage for small credentials; Android Keystore protects key material (S136), Apple Keychain stores small secrets (S137); verify plugin implementation, platform access options, backup/restore, device lock and failure cases. Do not assume all platforms share equivalent security or encrypted preferences. Use secure storage appropriately, not for unlimited caches. Minimize permissions and user data; redact diagnostics and crash reports. Web storage has different threat model and must not be described as equivalent to native secure storage.

Firebase (S138–S140): use explicit authorized environment and generated config matching app/flavor, distinguish client configuration from private admin credentials. Authentication identifies user; Firestore/Realtime Database/Storage rules and IAM enforce access, App Check is additional abuse protection, not authorization. Test allow/deny and account isolation in local emulator; server SDKs may bypass client rules and require IAM/service-side checks. Do not modify cloud projects, deploy rules, add analytics or export telemetry under this skill. No mandatory Firebase integration or paid service.

## Platform and performance research

Use Flutter constraints and existing tokens, responsive breakpoints based on available width, lazy lists for long collections, avoid overflow and excessive nesting. Account for safe areas, keyboard/insets, orientation, mouse/keyboard/touch and platform conventions. Semantics and native accessible widgets, meaningful labels, focus order, text scaling, contrast, error announcements and TalkBack/VoiceOver checks; web and desktop need actual keyboard/assistive-tech testing. Localize strings and plurals, locale-aware dates/numbers, RTL directionality and layouts (S131/S132). Do not hardcode English or disable text scaling to fix overflow.

Routing (S133): preserve existing Navigator/Router/package, validate deep links and route params, restore state as appropriate, protect screens but never substitute client route guard for server auth. Test back, deep link cold/warm start, nested routes and logout. Native channels (S134): typed request/response, explicit platform capability detection, errors including unavailable plugin, minimal permissions, lifecycle/thread constraints, no platform-specific APIs on unsupported targets. Check Android Gradle/SDK/JDK/Kotlin and iOS Xcode/deployment/Pods or existing package manager; web/desktop plugin support and conditional imports as applicable (S143). Do not assume mobile-only plugin works on web.

Performance (S128/S129): profile physical Android/iOS device in appropriate mode, web browser performance tools, desktop actual target. Record device, refresh rate, build mode, workload, warmup, frame-time distribution, jank, memory/GC and network conditions. 60/90/120Hz imply approximately 16.7/11.1/8.3ms frame budgets, not promised FPS. Identify UI vs raster bottleneck, use scoped selectors/const where applicable, lazy rendering, appropriately decoded images and bounded caches; avoid unnecessary intrinsic layout, opacity layers, heavy build work, excessive rebuilds. Use isolates for measured CPU bottlenecks with platform constraints (S123); never assume compute runs parallel on web. Check leak/disposal and memory growth across repeated navigation. Optimize based on measured baseline, do not sacrifice correctness/accessibility.

Release readiness (S141/S142/S144): verify SDK and lock, platform manifest, app identifier, versions, flavors, permissions and native compatibility. Android signed app bundle/APK and iOS archive/signing/provisioning have different requirements; debug install is not release certification. Use approved test signing and local builds only, never expose signing key/password, create store listing or publish without separate authorization. On unsupported environment mark build/device check NOT RUN. No claim of universal cross-platform support.

## Verification and maintenance

Apply required Test Design. Unit tests pure domain/repository mapping, error and sync policies, state transitions and stale/dispose behavior. Widget tests loading/data/empty/error/retry/offline, navigation effects, responsive constraints, semantics and text scaling; inject fakes not live services. Integration tests on authorized targets for real plugin, persistence, app lifecycle, offline/reconnect, deep links, auth/account isolation and relevant platform permissions. Test Firebase rules separately using local emulator synthetic identities if configured; never point tests at production.

Use actual installed SDK and project commands where supported: flutter analyze, flutter test, flutter test integration_test (target and harness dependent), appropriate local debug/profile/release builds only when authorized. Record exact Flutter/Dart/plugin versions, target OS/device/emulator, build mode, command, expected/actual and PASS/FAIL/NOT RUN/N/A. Test accessibility with applicable platform tools and real assistive technology; automated semantics are not full conformance. Profile representative workload and report measured distribution; no assumed FPS or memory savings. Check cancellation/disposal, repeated navigation, native unsupported fallback, localization/RTL, secure storage failure, cache/account cleanup. Signing/store deployment and actual production cloud changes excluded.

All labeled behavioral cases and snippets remain NOT RUN; Python structural CI is not a Flutter build or device test. Required Test Design draft remains unvalidated. Independent review and platform/host evidence required before promotion.

## Scope and dependency disposition

Activation: Flutter widget, state, navigation, network, storage or native integration feature. Authorized Flutter architecture, performance, accessibility or regression change. Exclusions: Native-only Swift/Kotlin work or browser HTML/React task without Flutter scope. Unrequested SDK/state library migration, cloud project changes or store publication. Unauthorized production Firebase access, signing secrets or telemetry upload. Prerequisites: Authorized feature and target platforms, Flutter/Dart versions, pubspec.lock, current architecture/state package and native toolchain. Existing API/data contract, offline/error states, privacy constraints, devices and tests; unknowns marked. Required test-design draft available; not validated. Real device, SDK, emulator and store evidence separate. Required edges: test-design. Preserve exact graph; all targets remain draft. No new edge or automatic activation. Recheck manifests, primary sources, tests and specialist evidence when versions change. No live host/application acceptance.
