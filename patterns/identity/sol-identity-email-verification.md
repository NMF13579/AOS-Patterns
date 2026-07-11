---
{
  "pattern_id": "SOL-IDENTITY-EMAIL-VERIFICATION",
  "title": "Email Verification",
  "category": "identity",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Show that the user controls the email address used for identity or notifications.",
  "problem": "Applications need a reliable confirmation channel for email ownership without creating a new attack surface.",
  "applies_when": "The system depends on email ownership for account activation, password recovery, or notifications.",
  "does_not_apply_when": "Email is only an optional profile field and does not affect account safety.",
  "prerequisites": [
    "email channel",
    "transactional messaging",
    "rate limiting",
    "audit logging"
  ],
  "required_user_flows": [
    "request verification",
    "deliver message",
    "activate token",
    "confirm verified status",
    "resend if needed"
  ],
  "required_invariants": [
    "token is unguessable",
    "verification cannot be replayed",
    "expired token rejected",
    "no account enumeration",
    "verification state explicit"
  ],
  "required_components": [
    "verification request handler",
    "token generator/store",
    "mail sender",
    "verification state store",
    "audit logger"
  ],
  "required_state": [
    "unverified",
    "pending verification",
    "verified",
    "expired",
    "delivery_failed"
  ],
  "required_failure_paths": [
    "expired link",
    "consumed link",
    "wrong token",
    "delivery failure",
    "rate limit exceeded"
  ],
  "required_security": [
    "token entropy",
    "state transition guard",
    "open redirect protection for return URLs",
    "anti-replay handling"
  ],
  "required_privacy": [
    "no account enumeration",
    "minimal message previews",
    "redacted logs"
  ],
  "required_observability": [
    "send success/failure",
    "verification completion rate",
    "retry count"
  ],
  "required_accessibility": [
    "accessible resend UI",
    "clear status on verification page"
  ],
  "implementation_variants": [
    "verification link",
    "verification code",
    "change-email confirmation"
  ],
  "required_decisions": [
    "verification TTL",
    "resend policy",
    "activation gating policy"
  ],
  "safe_defaults": [
    "require verification before sensitive actions",
    "generic failure text"
  ],
  "forbidden_shortcuts": [
    "mark verified on delivery only",
    "store verification token in clear text"
  ],
  "anti_patterns": [
    "verification link that redirects anywhere",
    "resend endpoint that leaks existence"
  ],
  "required_tasks": [
    "design token lifecycle",
    "implement send/confirm flow",
    "add failure handling",
    "test replay and expiry"
  ],
  "conditional_tasks": [
    "if changing email is allowed, add re-verification task"
  ],
  "ordering_constraints": [
    "issue token before activation",
    "verify before enabling dependent capabilities"
  ],
  "split_conditions": [
    "split if separate verified states exist for email and phone"
  ],
  "merge_conditions": [
    "merge only when token and state rules are identical"
  ],
  "required_validation": [
    "verification succeeds once",
    "expired token rejected",
    "resend rate limit enforced",
    "email state transitions correctly"
  ],
  "conditional_validation": [
    "change-email path validated if supported"
  ],
  "evidence_expectations": [
    "state transition test log",
    "delivery and retry evidence",
    "coverage trace for activation criteria"
  ],
  "required_patterns": [
    "SOL-MESSAGING-TRANSACTIONAL",
    "SOL-CROSS-RATE-LIMITING",
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-IDENTITY-USER-REGISTRATION",
    "SOL-IDENTITY-PASSWORD-RECOVERY",
    "SOL-CROSS-IDEMPOTENCY"
  ],
  "incompatible_patterns": [
    "email verification that grants irreversible privilege without confirmation"
  ],
  "composition_notes": "Usually composes with registration and recovery and must stay separate from password reset.",
  "source_ids": [
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "OWASP_FORGOT_PASSWORD_CHEATSHEET",
    "NIST_SP_800_63B",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "OWASP_FORGOT_PASSWORD_CHEATSHEET",
    "NIST_SP_800_63B",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Show that the user controls the email address used for identity or notifications.

## Проблема

Applications need a reliable confirmation channel for email ownership without creating a new attack surface.

## Когда применять

The system depends on email ownership for account activation, password recovery, or notifications.

## Когда не применять

Email is only an optional profile field and does not affect account safety.

## Пользовательские сценарии

- request verification
- deliver message
- activate token
- confirm verified status
- resend if needed

## Инварианты

- token is unguessable
- verification cannot be replayed
- expired token rejected
- no account enumeration
- verification state explicit

## Архитектурная схема

This pattern uses explicit components: verification request handler, token generator/store, mail sender, verification state store, audit logger.

## Данные и состояния

- unverified
- pending verification
- verified
- expired
- delivery_failed

## Failure paths

- expired link
- consumed link
- wrong token
- delivery failure
- rate limit exceeded

## Security

- token entropy
- state transition guard
- open redirect protection for return URLs
- anti-replay handling

## Privacy

- no account enumeration
- minimal message previews
- redacted logs

## Наблюдаемость

- send success/failure
- verification completion rate
- retry count

## Accessibility

- accessible resend UI
- clear status on verification page

## Варианты реализации

- verification link
- verification code
- change-email confirmation

## Trade-offs

- verification TTL
- resend policy
- activation gating policy

## Anti-patterns

- verification link that redirects anywhere
- resend endpoint that leaks existence

## Декомпозиция задач

- design token lifecycle
- implement send/confirm flow
- add failure handling
- test replay and expiry
- if changing email is allowed, add re-verification task

## Проверки

- verification succeeds once
- expired token rejected
- resend rate limit enforced
- email state transitions correctly
- change-email path validated if supported

## Evidence expectations

- state transition test log
- delivery and retry evidence
- coverage trace for activation criteria

## Связанные паттерны

- SOL-MESSAGING-TRANSACTIONAL
- SOL-CROSS-RATE-LIMITING
- SOL-CROSS-AUDIT-LOGGING
- SOL-IDENTITY-USER-REGISTRATION
- SOL-IDENTITY-PASSWORD-RECOVERY
- SOL-CROSS-IDEMPOTENCY
- email verification that grants irreversible privilege without confirmation

## Источники

- OWASP_AUTHENTICATION_CHEATSHEET
- OWASP_FORGOT_PASSWORD_CHEATSHEET
- NIST_SP_800_63B
- OWASP_LOGGING_CHEATSHEET
