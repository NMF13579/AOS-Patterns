---
{
  "pattern_id": "SOL-IDENTITY-PASSWORD-RECOVERY",
  "title": "Password Recovery",
  "category": "identity",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Restore access safely after a user loses or suspects compromise of a password.",
  "problem": "Recovery flows are a common attack target and must avoid enumeration, replay, and weak token handling.",
  "applies_when": "A verified or partially verified user needs a password reset or access recovery path.",
  "does_not_apply_when": "The product does not use passwords or recovery is delegated to a separate identity provider.",
  "prerequisites": [
    "email or other recovery channel",
    "rate limiting",
    "transactional messaging",
    "audit logging"
  ],
  "required_user_flows": [
    "request recovery",
    "receive message",
    "present token",
    "choose new password",
    "decide session revocation"
  ],
  "required_invariants": [
    "no account enumeration",
    "token is unguessable",
    "token representation stored safely",
    "single-use contract",
    "replay resistance"
  ],
  "required_components": [
    "recovery request handler",
    "token generator",
    "token store",
    "delivery channel",
    "password reset handler",
    "audit logger"
  ],
  "required_state": [
    "requested",
    "delivered",
    "expired",
    "consumed",
    "invalid",
    "delivery_failed",
    "password_changed"
  ],
  "required_failure_paths": [
    "unknown account response",
    "expired token",
    "already consumed token",
    "delivery failure",
    "bad redirect target",
    "policy rejection"
  ],
  "required_security": [
    "token entropy",
    "hashed token storage or equivalent",
    "atomic single-use enforcement requirement",
    "open redirect protection",
    "rate limiting"
  ],
  "required_privacy": [
    "same response for existing and missing account",
    "no token in logs",
    "no secret in message previews"
  ],
  "required_observability": [
    "request count",
    "delivery status",
    "token consumption count",
    "failure classification"
  ],
  "required_accessibility": [
    "accessible reset form",
    "email text readable without client-side dependence"
  ],
  "implementation_variants": [
    "email link reset",
    "code-based reset",
    "support-assisted recovery with manual checkpoint"
  ],
  "required_decisions": [
    "session invalidation policy",
    "token TTL",
    "token storage form",
    "delivery retry policy"
  ],
  "safe_defaults": [
    "short token TTL",
    "single use contract",
    "generic response",
    "invalidate sessions on password change unless human decides otherwise"
  ],
  "forbidden_shortcuts": [
    "store recovery token in plaintext",
    "expose whether the account exists",
    "accept token after expiry"
  ],
  "anti_patterns": [
    "password reset link with open redirect",
    "recovery endpoint that creates a session before password change"
  ],
  "required_tasks": [
    "model recovery states",
    "implement token issue/consume flow",
    "add retry and delivery failure handling",
    "build negative token tests"
  ],
  "conditional_tasks": [
    "if multi-channel recovery is allowed, add channel selection task",
    "if sessions are invalidated on reset, add revocation task"
  ],
  "ordering_constraints": [
    "request before token issuance",
    "token validation before password change",
    "password change before optional revocation"
  ],
  "split_conditions": [
    "split when recovery channels differ in policy"
  ],
  "merge_conditions": [
    "merge only when validation and delivery contract are identical"
  ],
  "required_validation": [
    "request does not enumerate accounts",
    "valid token accepted once",
    "reused token rejected",
    "expired token rejected",
    "delivery failure handled"
  ],
  "conditional_validation": [
    "session revocation validated if policy requires it"
  ],
  "evidence_expectations": [
    "negative token matrix",
    "audit event sample",
    "delivery failure report",
    "coverage trace to recovery acceptance criteria"
  ],
  "required_patterns": [
    "SOL-MESSAGING-TRANSACTIONAL",
    "SOL-CROSS-RATE-LIMITING",
    "SOL-CROSS-AUDIT-LOGGING",
    "SOL-IDENTITY-SESSION-MANAGEMENT"
  ],
  "related_patterns": [
    "SOL-IDENTITY-PASSWORD-AUTHENTICATION",
    "SOL-IDENTITY-EMAIL-VERIFICATION",
    "SOL-CROSS-IDEMPOTENCY"
  ],
  "incompatible_patterns": [
    "open-ended recovery without token expiry",
    "password recovery that silently grants new sessions"
  ],
  "composition_notes": "Must compose with transactional messaging, rate limiting, and a human decision on session invalidation.",
  "source_ids": [
    "OWASP_FORGOT_PASSWORD_CHEATSHEET",
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "NIST_SP_800_63B",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "OWASP_FORGOT_PASSWORD_CHEATSHEET",
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "NIST_SP_800_63B",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Restore access safely after a user loses or suspects compromise of a password.

## Проблема

Recovery flows are a common attack target and must avoid enumeration, replay, and weak token handling.

## Когда применять

A verified or partially verified user needs a password reset or access recovery path.

## Когда не применять

The product does not use passwords or recovery is delegated to a separate identity provider.

## Пользовательские сценарии

- request recovery
- receive message
- present token
- choose new password
- decide session revocation

## Инварианты

- no account enumeration
- token is unguessable
- token representation stored safely
- single-use contract
- replay resistance

## Архитектурная схема

This pattern uses explicit components: recovery request handler, token generator, token store, delivery channel, password reset handler, audit logger.

## Данные и состояния

- requested
- delivered
- expired
- consumed
- invalid
- delivery_failed
- password_changed

## Failure paths

- unknown account response
- expired token
- already consumed token
- delivery failure
- bad redirect target
- policy rejection

## Security

- token entropy
- hashed token storage or equivalent
- atomic single-use enforcement requirement
- open redirect protection
- rate limiting

## Privacy

- same response for existing and missing account
- no token in logs
- no secret in message previews

## Наблюдаемость

- request count
- delivery status
- token consumption count
- failure classification

## Accessibility

- accessible reset form
- email text readable without client-side dependence

## Варианты реализации

- email link reset
- code-based reset
- support-assisted recovery with manual checkpoint

## Trade-offs

- session invalidation policy
- token TTL
- token storage form
- delivery retry policy

## Anti-patterns

- password reset link with open redirect
- recovery endpoint that creates a session before password change

## Декомпозиция задач

- model recovery states
- implement token issue/consume flow
- add retry and delivery failure handling
- build negative token tests
- if multi-channel recovery is allowed, add channel selection task
- if sessions are invalidated on reset, add revocation task

## Проверки

- request does not enumerate accounts
- valid token accepted once
- reused token rejected
- expired token rejected
- delivery failure handled
- session revocation validated if policy requires it

## Evidence expectations

- negative token matrix
- audit event sample
- delivery failure report
- coverage trace to recovery acceptance criteria

## Связанные паттерны

- SOL-MESSAGING-TRANSACTIONAL
- SOL-CROSS-RATE-LIMITING
- SOL-CROSS-AUDIT-LOGGING
- SOL-IDENTITY-SESSION-MANAGEMENT
- SOL-IDENTITY-PASSWORD-AUTHENTICATION
- SOL-IDENTITY-EMAIL-VERIFICATION
- SOL-CROSS-IDEMPOTENCY
- open-ended recovery without token expiry
- password recovery that silently grants new sessions

## Источники

- OWASP_FORGOT_PASSWORD_CHEATSHEET
- OWASP_AUTHENTICATION_CHEATSHEET
- NIST_SP_800_63B
- OWASP_LOGGING_CHEATSHEET
