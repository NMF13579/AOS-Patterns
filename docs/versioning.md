# Versioning

Pattern versioning is semver-like and stable:

- pattern IDs do not change
- deleted IDs are never reused
- breaking changes require a new version and a clear note in the registry
- the library uses pinned revisions for consumption
- digest is integrity support, not authenticity proof

## First-version upper bound

The initial release is intentionally bounded to a digest-backed snapshot (`DIGEST_BOUND`) and remains advisory-only.
