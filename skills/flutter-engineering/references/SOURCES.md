# Source matrix

New records checked 2026-12-15; reused records retain original date. Primary documentary evidence, original procedures/examples; no upstream skill code imported. Review further reuse rights.

| ID | Source | Version | Claim |
|---|---|---|---|
| S120 | [Flutter: Guide to app architecture](https://docs.flutter.dev/app-architecture/guide) | Living guide | Separate UI and data responsibilities; repositories and view models; domain layer when justified. |
| S121 | [Flutter: Architecture recommendations](https://docs.flutter.dev/app-architecture/recommendations) | Living guide | Testable separation, immutable models, dependency injection and routing choices. |
| S122 | [Flutter: Offline-first support](https://docs.flutter.dev/app-architecture/design-patterns/offline-first) | Living guide | Repositories coordinate local/remote data and explicit synchronization policies. |
| S123 | [Dart: Concurrency](https://dart.dev/language/concurrency) | Living guide | Async I/O is not automatic parallel CPU work; isolates have separate state. |
| S124 | [Flutter: BuildContext.mounted](https://api.flutter.dev/flutter/widgets/BuildContext/mounted.html) | SDK API reference; verify supported SDK | Use context only while mounted, including after async gaps. |
| S125 | [Bloc project: flutter_bloc package](https://pub.dev/packages/flutter_bloc) | Package publisher documentation; match lockfile | BlocBuilder renders, BlocListener handles effects, selectors restrict rebuilds. |
| S126 | [Riverpod project: Automatic disposal](https://riverpod.dev/docs/concepts2/auto_dispose) | Current guide; APIs differ by major | Manage provider lifecycle, disposal and owned resources. |
| S127 | [Provider project: provider package](https://pub.dev/packages/provider) | Package publisher documentation; match lockfile | Choose read/watch/select according to dependency and rebuild requirements. |
| S128 | [Flutter: Performance best practices](https://docs.flutter.dev/perf/best-practices) | Living guide | Reduce unnecessary rebuilds, layout/paint cost and expensive operations based on measurement. |
| S129 | [Flutter: Performance profiling](https://docs.flutter.dev/perf/ui-performance) | Living guide | Profile mobile on representative physical devices; debug performance is not release evidence. |
| S130 | [Flutter: Testing overview](https://docs.flutter.dev/testing/overview) | Living guide | Combine unit, widget and integration checks appropriate to risks. |
| S131 | [Flutter: Accessibility](https://docs.flutter.dev/ui/accessibility) | Living guide | Use semantics, accessible interactions and platform assistive technology. |
| S132 | [Flutter: Internationalizing Flutter apps](https://docs.flutter.dev/ui/internationalization) | Living guide | Use localization resources, locale-specific formatting and directional layout. |
| S133 | [Flutter: Navigation and routing](https://docs.flutter.dev/ui/navigation) | Living guide | Choose existing navigation strategy; handle deep links and platform back behavior. |
| S134 | [Flutter: Platform channels](https://docs.flutter.dev/platform-integration/platform-channels) | Living guide | Define typed platform boundaries and handle platform errors/thread constraints. |
| S135 | [Flutter: Networking](https://docs.flutter.dev/data-and-backend/networking) | Living guide | Use explicit networking and response handling; inspect platform restrictions. |
| S136 | [Android Developers: Android Keystore](https://developer.android.com/privacy-and-security/keystore) | Living platform reference | Protect cryptographic key material with platform-backed mechanisms where supported. |
| S137 | [Apple: Keychain services](https://developer.apple.com/documentation/security/keychain-services) | Living platform reference | Use platform credential storage and appropriate access properties. |
| S138 | [Firebase: Flutter setup](https://firebase.google.com/docs/flutter/setup) | Living guide | Configure SDK per platform and authorized environment; no embedded admin credentials. |
| S139 | [Firebase: Security checklist](https://firebase.google.com/support/guides/security-checklist) | Living guide | Separate Authentication, authorization rules/IAM and App Check; test rules locally. |
| S140 | [Firebase: Security Rules emulator tests](https://firebase.google.com/docs/rules/unit-tests) | Living guide | Verify allowed/denied cases in local emulator with synthetic identities. |
| S141 | [Flutter: Android release](https://docs.flutter.dev/deployment/android) | Living guide | Distinguish debug artifacts and signed release bundle; verify actual SDK/signing requirements. |
| S142 | [Flutter: iOS release](https://docs.flutter.dev/deployment/ios) | Living guide | iOS archive, signing and provisioning require target-specific toolchain. |
| S143 | [Flutter: Supported deployment platforms](https://docs.flutter.dev/reference/supported-platforms) | Living support matrix; match installed SDK | Platform support varies by SDK, OS and architecture. |
| S144 | [Flutter: SDK archive](https://docs.flutter.dev/install/archive?tab=macos) | Living release archive | Identify exact Flutter and paired Dart release; pin project toolchain. |
| S53 | [OWASP: Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Living guidance | Deny by default, least privilege, server-side authorization for every relevant request. |
| S58 | [OWASP: Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) | Living guidance | Manage secret access, rotation and lifecycle without hardcoded credentials. |
| S66 | [Dart project: Dart DevTools](https://dart.dev/tools/dart-devtools) | Living documentation | Debugger and performance tools for Dart and Flutter; verify SDK and target support. |
| S88 | [IETF: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) | RFC 9110, June 2022 | Method semantics, conditional requests, status codes and idempotence; non-idempotent retries require care. |
