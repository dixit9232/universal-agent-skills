# Developer checks

Prerequisites: trusted local checkout, Python 3.13 and pinned dependencies in requirements.lock. Use isolated virtualenv. No dependency downloads during validation; first-time offline setup requires verified wheelhouse. The version inventory remains in requirements.lock; normal CI now enforces the previously observed wheel hashes in requirements.verified-wheels.lock. Unobserved wheel variants fail closed and require separate qualification. Independent authenticity and rights clearance remain open. Commands:
```sh
python -m tools.check_style
python -m compileall -q tools tests/phase04
python -m tools.uas validate
python -m unittest discover -s tests/phase04 -p "test_*.py" -v
python -m tools.uas generate-registry
python -m tools.uas check-registry
```
Use `python -m tools.uas validate --root /absolute/trusted/checkout` for a separate trusted checkout. Exit 0 success, 1 invalid content or stale registry, 2 usage/I/O/internal. Errors are sanitized relative diagnostics; warning W_LENGTH does not fail. Only explicit generate-registry writes registry/registry.json; no canonical files changed. Check-only compares bytes. Safe parsing rejects tags, anchors, aliases, duplicate keys, multiple docs, merges and excessive nesting. Path checks reject traversal, links, hardlinks, Windows device names and case collisions. A concurrently hostile filesystem is out of scope; do not run in an untrusted writable root. CommonMark link/image tokens and reference definitions are checked, fenced/inline code is not treated as a link, raw HTML and prohibited schemes are rejected in skill documents. Anchor existence, unresolved reference labels treated by CommonMark as plain text, and external URL availability require review. The parser never renders or fetches content. No host execution, remote schema retrieval, script execution or actual release verification. Manual review required for source truth, license/rights, activation, behavior and real authorization. Platform tests and upstream skills-ref execution require actual access. See current verification report for executed checks.

Style check is a bounded stdlib syntax, UTF-8, LF, final-newline and whitespace check, not a comprehensive formatter. Follow .editorconfig. Windows inventory uses fresh os.stat(..., follow_symlinks=False) rather than DirEntry.stat(), whose Windows link-count and file-identity values may be zero (https://docs.python.org/3.13/library/os.html#os.DirEntry.stat). Real hard links remain rejected.


## Scoped dependency artifact qualification

The separate `dependency-artifacts` workflow verifies exact runner-selected wheels against PyPI release SHA-256 records, records license-file hashes and tests an offline hash-enforced installation in a temporary virtual environment. See `docs/phase09-artifact-evidence.json`, `requirements.verified-wheels.lock` and `docs/phase09-qualification.md`. The observed hash allowlist is limited to the recorded Linux x86_64, Windows AMD64 and macOS ARM64 selections (36 observations, 16 distinct hashes). Other interpreter/platform selections remain unqualified. Do not treat a same-index hash match as independent provenance or license clearance. Normal validation remains offline after setup. CI setup now installs from the observed hash lock with --require-hashes; no fallback to version-only installation. The qualification command `python -m tools.dependency_artifacts --qualify` is explicit and networked during wheel acquisition; run only in a disposable authorized environment. No publishing or release approval implied.
