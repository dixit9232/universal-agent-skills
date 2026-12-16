# Defensive control decisions

ASVS 5.0.0 (S51) is a web application verification standard; choose scope and map exact applicable requirement IDs from the pinned version during actual assessment. NIST SSDF 1.1 (S52) informs lifecycle practice. Cheat sheets S53–S62 are informative, not compliance guarantees.

| Boundary | Preferred defense | Verification |
|---|---|---|
| Identity and session | Established auth library; verify session/token integrity, expiry and expected issuer/audience where applicable; secure recovery and abuse limits | Synthetic valid/invalid/expired sessions; no sensitive output |
| Object and action access | Server-side policy for actor, action, tenant and resource; deny by default | Owner allowed, non-owner denied, no mutation |
| Input and storage | Allowlisted type/range/size/business invariants; parameterized queries; approved identifier mapping | Boundary invalid input rejected, data preserved |
| Browser output | Context-safe rendering; rich HTML only with appropriate maintained sanitizer; no unsafe sinks | Synthetic plain text displayed as text; no executable markup |
| Password storage | Established adaptive hashing library with salts and version-matched work factor; secure migration | Valid login and invalid denial; no plaintext storage or logs |
| Cookie-based requests | Framework CSRF mechanism for state changes; appropriate cookie settings, SameSite defense in depth | Missing/invalid token denied in controlled tests; valid flow works |
| Secrets and logging | Externalize secrets, least privilege, lifecycle/rotation; redact tokens/passwords and protect logs | Synthetic sentinel absent from output, safe useful event |
| Dependency/config | Verified manifests/lockfile, applicable security advisories and supported versions; review changes | Reproduce pinned install and relevant regression; scan only with authorization |

Do not confuse CORS with access control, encryption with authentication, JWT decoding with signature validation, or input validation with contextual encoding. Use trusted framework mechanisms and explicit version checks. A client cannot enforce a server authorization boundary. For file uploads use bounded size/type policy, safe storage and server authorization; for outbound URL fetches restrict authorized destinations and use reviewed controls against unintended network access. Do not create attack payloads or test live systems. Threat modeling and supply-chain specialists handle larger scope; no implicit mandatory dependency.

For token verification, constrain allowed algorithms and trusted keys to the configured issuer/token type; reject invalid signature, expiry and required claims before use. Do not trust key URLs or algorithm choices from an unverified token. For password migration, prefer a supported adaptive password hash (Argon2id where appropriate); choose parameters from current platform guidance and measured capacity. Upgrade after successful authentication or require reset for accounts that cannot be safely migrated; do not export decrypted passwords or retain reversible copies. Keep safe HTTP methods free of state changes; enforce CSRF on protected cookie-authenticated mutations. Test wrong tenant with an otherwise valid session and verify denial does not disclose protected data.

Original defensive pseudocode (not executable): authenticate request; derive actor/tenant from trusted context; authorize requested action against requested object; reject if policy denies; validate allowed changes; apply transaction; return minimal response. Ensure checks apply at all alternate entry points; avoid TOCTOU by integrating policy with mutation where necessary.
