---
{
  "pattern_id": "SOL-IDENTITY-PASSWORD-AUTHENTICATION",
  "title": "Password Authentication",
  "category": "identity",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Authenticate a known identity using a password while staying fail-closed.",
  "problem": "Password login must defend against credential stuffing, username enumeration, and privacy leaks.",
  "applies_when": "A user presents a password as a primary authenticator or step-up secret.",
  "does_not_apply_when": "The product uses only external identity providers or passwordless authenticators.",
  "prerequisites": [
    "stored password hash",
    "rate limiting",
    "audit logging",
    "password recovery path"
  ],
  "required_user_flows": [
    "submit credentials",
    "check credential validity",
    "create or refresh session",
    "return privacy-safe outcome"
  ],
  "required_invariants": [
    "separate authentication from authorization",
    "no plaintext password storage",
    "consistent failure semantics",
    "MFA hook preserved"
  ],
  "required_components": [
    "credential verifier",
    "password hash store",
    "rate limiter",
    "session issuer",
    "audit logger"
  ],
  "required_state": [
    "authenticated",
    "failed attempt",
    "locked or throttled",
    "requires recovery"
  ],
  "required_failure_paths": [
    "wrong password",
    "unknown account",
    "locked account",
    "rate limit exceeded",
    "verification backend down"
  ],
  "required_security": [
    "strong password hashing",
    "timing-safe comparison",
    "brute-force resistance",
    "MFA extension point",
    "secure transport"
  ],
  "required_privacy": [
    "same user-facing message for unknown account and wrong password",
    "redacted secrets in logs"
  ],
  "required_observability": [
    "success/failure counts",
    "throttle counts",
    "credential replay indicators"
  ],
  "required_accessibility": [
    "accessible form labels",
    "error summary tied to fields",
    "focus management after errors"
  ],
  "implementation_variants": [
    "password plus session cookie",
    "password plus token exchange",
    "password plus step-up challenge"
  ],
  "required_decisions": [
    "hash algorithm and work factor",
    "lockout vs progressive delay",
    "MFA policy",
    "session issuance boundary"
  ],
  "safe_defaults": [
    "deny by default",
    "progressive throttling",
    "generic error text"
  ],
  "forbidden_shortcuts": [
    "log raw passwords",
    "combine auth and authorization",
    "skip rate limiting on login"
  ],
  "anti_patterns": [
    "revealing whether a username exists",
    "storing passwords in reversible form"
  ],
  "required_tasks": [
    "research password policy",
    "design verification boundary",
    "implement auth flow",
    "add brute-force protections",
    "test privacy-safe errors"
  ],
  "conditional_tasks": [
    "if MFA is enabled, create step-up task",
    "if legacy hashes exist, create migration task"
  ],
  "ordering_constraints": [
    "verify credential before session creation",
    "session creation before authorization evaluation"
  ],
  "split_conditions": [
    "split when external IdP handles primary auth",
    "split when recovery uses separate channel"
  ],
  "merge_conditions": [
    "merge only if credential verification and session issuance are not separately observable"
  ],
  "required_validation": [
    "correct password accepted",
    "wrong password rejected",
    "unknown account indistinguishable",
    "rate limit enforced"
  ],
  "conditional_validation": [
    "MFA hook exercised when enabled"
  ],
  "evidence_expectations": [
    "test matrix for success/failure/privacy",
    "audit event sample",
    "hashing configuration record"
  ],
  "required_patterns": [
    "SOL-CROSS-RATE-LIMITING",
    "SOL-CROSS-AUDIT-LOGGING",
    "SOL-IDENTITY-SESSION-MANAGEMENT"
  ],
  "related_patterns": [
    "SOL-IDENTITY-PASSWORD-RECOVERY",
    "SOL-IDENTITY-EMAIL-VERIFICATION",
    "SOL-AUTHORIZATION-ROLE-BASED-ACCESS"
  ],
  "incompatible_patterns": [
    "passwordless-only authentication",
    "authorization embedded in password check"
  ],
  "composition_notes": "Requires session management for post-login state and may depend on recovery and verification flows.",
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

Authenticate a known identity using a password while staying fail-closed.

## Проблема

Password login must defend against credential stuffing, username enumeration, and privacy leaks.

## Когда применять

A user presents a password as a primary authenticator or step-up secret.

## Когда не применять

The product uses only external identity providers or passwordless authenticators.

## Пользовательские сценарии

- submit credentials
- check credential validity
- create or refresh session
- return privacy-safe outcome

## Инварианты

- separate authentication from authorization
- no plaintext password storage
- consistent failure semantics
- MFA hook preserved

## Архитектурная схема

This pattern uses explicit components: credential verifier, password hash store, rate limiter, session issuer, audit logger.

## Данные и состояния

- authenticated
- failed attempt
- locked or throttled
- requires recovery

## Failure paths

- wrong password
- unknown account
- locked account
- rate limit exceeded
- verification backend down

## Security

- strong password hashing
- timing-safe comparison
- brute-force resistance
- MFA extension point
- secure transport

## Privacy

- same user-facing message for unknown account and wrong password
- redacted secrets in logs

## Наблюдаемость

- success/failure counts
- throttle counts
- credential replay indicators

## Accessibility

- accessible form labels
- error summary tied to fields
- focus management after errors

## Варианты реализации

- password plus session cookie
- password plus token exchange
- password plus step-up challenge

## Trade-offs

- hash algorithm and work factor
- lockout vs progressive delay
- MFA policy
- session issuance boundary

## Anti-patterns

- revealing whether a username exists
- storing passwords in reversible form

## Декомпозиция задач

- research password policy
- design verification boundary
- implement auth flow
- add brute-force protections
- test privacy-safe errors
- if MFA is enabled, create step-up task
- if legacy hashes exist, create migration task

## Проверки

- correct password accepted
- wrong password rejected
- unknown account indistinguishable
- rate limit enforced
- MFA hook exercised when enabled

## Evidence expectations

- test matrix for success/failure/privacy
- audit event sample
- hashing configuration record

## Связанные паттерны

- SOL-CROSS-RATE-LIMITING
- SOL-CROSS-AUDIT-LOGGING
- SOL-IDENTITY-SESSION-MANAGEMENT
- SOL-IDENTITY-PASSWORD-RECOVERY
- SOL-IDENTITY-EMAIL-VERIFICATION
- SOL-AUTHORIZATION-ROLE-BASED-ACCESS
- passwordless-only authentication
- authorization embedded in password check

## Источники

- OWASP_AUTHENTICATION_CHEATSHEET
- NIST_SP_800_63B
- OWASP_LOGGING_CHEATSHEET
