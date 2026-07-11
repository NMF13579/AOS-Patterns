---
{
  "pattern_id": "SOL-IDENTITY-USER-REGISTRATION",
  "title": "User Registration",
  "category": "identity",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Register a new identity safely and predictably.",
  "problem": "Applications need a secure way to create user accounts without enabling enumeration, abuse, or ambiguous ownership.",
  "applies_when": "A product must let an unauthenticated person create an account tied to a user-controlled identifier.",
  "does_not_apply_when": "Accounts are provisioned only by an administrator or through enterprise directory sync.",
  "prerequisites": [
    "email channel available",
    "password policy",
    "rate limiting",
    "audit logging"
  ],
  "required_user_flows": [
    "submit registration request",
    "validate input",
    "confirm account creation result",
    "transition to verification or login"
  ],
  "required_invariants": [
    "one account per unique identity key",
    "deny by default on partial state",
    "no implicit privilege grant",
    "no account enumeration"
  ],
  "required_components": [
    "registration form/API",
    "identity store",
    "password policy service",
    "rate limit policy",
    "audit event publisher"
  ],
  "required_state": [
    "pending identity",
    "active identity",
    "blocked/duplicate identity"
  ],
  "required_failure_paths": [
    "duplicate email or username",
    "policy violation",
    "rate limit exceeded",
    "storage failure"
  ],
  "required_security": [
    "CSRF protection for browser flows",
    "credential handling without plaintext storage",
    "abuse-resistant account creation"
  ],
  "required_privacy": [
    "minimal error disclosure",
    "no identity existence leak",
    "redacted audit fields"
  ],
  "required_observability": [
    "attempt count",
    "duplicate count",
    "policy rejection count",
    "audit correlation id"
  ],
  "required_accessibility": [
    "keyboard-only submission",
    "screen-reader labels",
    "error text tied to inputs"
  ],
  "implementation_variants": [
    "email-first registration",
    "username-first registration",
    "invite-code registration"
  ],
  "required_decisions": [
    "identity key",
    "verification requirement",
    "password policy source",
    "welcome notification channel"
  ],
  "safe_defaults": [
    "verify email before sensitive actions",
    "deny duplicates",
    "store only normalized identity values"
  ],
  "forbidden_shortcuts": [
    "auto-approve admin role",
    "reuse mutable identifiers as account primary keys"
  ],
  "anti_patterns": [
    "account creation with silent privilege escalation",
    "registration endpoint that reveals account existence"
  ],
  "required_tasks": [
    "research registration boundaries",
    "design state model",
    "implement request handling",
    "wire audit event",
    "build positive/negative tests"
  ],
  "conditional_tasks": [
    "if email verification is mandatory, add verification link flow",
    "if invitation-based, add invite token validation"
  ],
  "ordering_constraints": [
    "policy decisions before implementation",
    "state transitions before UI polish"
  ],
  "split_conditions": [
    "split when identity proofing is external",
    "split when invite acceptance is delegated"
  ],
  "merge_conditions": [
    "merge when flows share identical policy and state rules"
  ],
  "required_validation": [
    "positive registration accepted",
    "duplicate rejected",
    "rate limit enforced",
    "audit event emitted"
  ],
  "conditional_validation": [
    "verification handoff validated if email verification is enabled"
  ],
  "evidence_expectations": [
    "task graph with registration checks",
    "test logs for duplicate and abuse cases",
    "audit sample with redaction"
  ],
  "required_patterns": [
    "SOL-CROSS-RATE-LIMITING",
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-IDENTITY-EMAIL-VERIFICATION",
    "SOL-IDENTITY-PASSWORD-AUTHENTICATION",
    "SOL-IDENTITY-SESSION-MANAGEMENT"
  ],
  "incompatible_patterns": [
    "automatic account approval",
    "silent privileged account creation"
  ],
  "composition_notes": "Composes with email verification and password authentication. Do not collapse it into authentication.",
  "source_ids": [
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "NIST_SP_800_63B",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "NIST_SP_800_63B",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Register a new identity safely and predictably.

## Проблема

Applications need a secure way to create user accounts without enabling enumeration, abuse, or ambiguous ownership.

## Когда применять

A product must let an unauthenticated person create an account tied to a user-controlled identifier.

## Когда не применять

Accounts are provisioned only by an administrator or through enterprise directory sync.

## Пользовательские сценарии

- submit registration request
- validate input
- confirm account creation result
- transition to verification or login

## Инварианты

- one account per unique identity key
- deny by default on partial state
- no implicit privilege grant
- no account enumeration

## Архитектурная схема

This pattern uses explicit components: registration form/API, identity store, password policy service, rate limit policy, audit event publisher.

## Данные и состояния

- pending identity
- active identity
- blocked/duplicate identity

## Failure paths

- duplicate email or username
- policy violation
- rate limit exceeded
- storage failure

## Security

- CSRF protection for browser flows
- credential handling without plaintext storage
- abuse-resistant account creation

## Privacy

- minimal error disclosure
- no identity existence leak
- redacted audit fields

## Наблюдаемость

- attempt count
- duplicate count
- policy rejection count
- audit correlation id

## Accessibility

- keyboard-only submission
- screen-reader labels
- error text tied to inputs

## Варианты реализации

- email-first registration
- username-first registration
- invite-code registration

## Trade-offs

- identity key
- verification requirement
- password policy source
- welcome notification channel

## Anti-patterns

- account creation with silent privilege escalation
- registration endpoint that reveals account existence

## Декомпозиция задач

- research registration boundaries
- design state model
- implement request handling
- wire audit event
- build positive/negative tests
- if email verification is mandatory, add verification link flow
- if invitation-based, add invite token validation

## Проверки

- positive registration accepted
- duplicate rejected
- rate limit enforced
- audit event emitted
- verification handoff validated if email verification is enabled

## Evidence expectations

- task graph with registration checks
- test logs for duplicate and abuse cases
- audit sample with redaction

## Связанные паттерны

- SOL-CROSS-RATE-LIMITING
- SOL-CROSS-AUDIT-LOGGING
- SOL-IDENTITY-EMAIL-VERIFICATION
- SOL-IDENTITY-PASSWORD-AUTHENTICATION
- SOL-IDENTITY-SESSION-MANAGEMENT
- automatic account approval
- silent privileged account creation

## Источники

- OWASP_AUTHENTICATION_CHEATSHEET
- NIST_SP_800_63B
- OWASP_LOGGING_CHEATSHEET
