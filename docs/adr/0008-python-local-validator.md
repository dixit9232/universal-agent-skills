# ADR 0008 — Python local validator (supersedes ADR 0003 toolchain)

Date: 2026-12-15. Status: selected implementation direction; qualification pending.

The execution environment has Python 3.13.5, jsonschema 4.26.0, ruamel.yaml 0.18.17 and pinned dependencies available, but Node 24, pnpm and Ajv/YAML packages are unavailable and network access is blocked. Installing the previously proposed TypeScript stack cannot be verified here. Choose Python 3.13 with ruamel.yaml safe YAML 1.2 parsing, jsonschema Draft 2020-12 and standard-library unittest. Keep content and schema independent of language. Exact installed versions are in requirements.lock; fresh install and dependency hash/security qualification are separate gates. No paid service. This changes the local contributor toolchain, not the canonical format or host compatibility claims.

Sources checked 2026-12-15: https://docs.python.org/3.13/ ; https://yaml.dev/doc/ruamel.yaml/api/ ; https://python-jsonschema.readthedocs.io/en/stable/validate/ . Installed distribution metadata and local versions are evidence; not a complete security or legal audit.

Revisit if reproducible cross-platform installation fails or a measured need warrants TypeScript; preserve schema/registry/CLI contracts. No automatic migration or runtime dependency on Python for skill consumption. FR-003, FR-017, NFR-001, NFR-003, NFR-005, NFR-013.
