# Composition Rules

Composition checks the selected patterns as a set.

## What to verify

- prerequisites exist
- required patterns exist
- incompatible patterns are not selected together
- safe defaults do not conflict
- task ordering is valid
- validation obligations are not duplicated or omitted
- scope is not expanded by the library
- unresolved decisions are surfaced, not hidden

## Example compositions

### Password recovery

Requires:
- transactional messaging
- rate limiting
- audit logging
- a human decision on session invalidation

### Bulk messaging

Requires:
- rate limiting
- idempotency
- retry
- audit logging

If a required cross-cutting pattern is missing, the composition is blocked.
