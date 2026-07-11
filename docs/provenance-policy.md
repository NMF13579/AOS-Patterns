# Provenance Policy

## Rules

- prefer authoritative sources first
- do not copy large fragments
- extract the principle, then normalize it
- note conflicts instead of hiding them
- use `UNKNOWN_BLOCKED` when a required factual claim cannot be verified
- keep security-critical claims tied to source IDs

## Source fields

Each source entry records:
- `source_id`
- `title`
- `organization`
- `source_type`
- `version_or_revision`
- `retrieved_at`
- `url`
- `license`
- `authority_level`
- `used_for`
