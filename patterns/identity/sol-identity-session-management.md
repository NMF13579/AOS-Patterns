---
{
  "pattern_id": "SOL-IDENTITY-SESSION-MANAGEMENT",
  "title": "Session Management",
  "category": "identity",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Manage authenticated state safely across devices and over time.",
  "problem": "Applications need a bounded lifecycle for session state, including rotation and revocation, without leaking secrets.",
  "applies_when": "The application maintains state after authentication or uses bearer/session tokens.",
  "does_not_apply_when": "Each request is independently authenticated with no retained client state.",
  "prerequisites": [
    "successful authentication",
    "secure transport",
    "session store or token strategy",
    "audit logging"
  ],
  "required_user_flows": [
    "issue session",
    "rotate session",
    "logout",
    "revocation after security event",
    "multi-device session listing"
  ],
  "required_invariants": [
    "session identifier is secret",
    "session expiry is explicit",
    "logout revokes local and/or server state",
    "authentication and authorization stay separate"
  ],
  "required_components": [
    "session issuer",
    "session validator",
    "revocation list or store",
    "device/session registry",
    "audit logger"
  ],
  "required_state": [
    "active",
    "expired",
    "revoked",
    "rotated",
    "multi-device"
  ],
  "required_failure_paths": [
    "expired session",
    "revoked session",
    "unknown session",
    "rotation race",
    "store unavailable"
  ],
  "required_security": [
    "secure cookie or equivalent transport",
    "rotation on privilege change",
    "anti-fixation controls"
  ],
  "required_privacy": [
    "session metadata minimization",
    "no secret material in logs",
    "device labels optional and user-controlled"
  ],
  "required_observability": [
    "active session count",
    "revocation count",
    "rotation count",
    "anomalous reuse signals"
  ],
  "required_accessibility": [
    "keyboard-accessible session controls",
    "clear logout confirmation",
    "accessible device list"
  ],
  "implementation_variants": [
    "server-side opaque sessions",
    "signed tokens with revocation store",
    "hybrid session tokens"
  ],
  "required_decisions": [
    "session lifetime",
    "rotation triggers",
    "device granularity",
    "revocation propagation strategy"
  ],
  "safe_defaults": [
    "short-lived sessions for sensitive areas",
    "rotate after login and privilege change",
    "deny on validation uncertainty"
  ],
  "forbidden_shortcuts": [
    "reuse passwords as sessions",
    "skip revocation path",
    "store sessions without expiry"
  ],
  "anti_patterns": [
    "logout only on client without revocation story",
    "session reuse after password reset without policy decision"
  ],
  "required_tasks": [
    "design session lifecycle",
    "implement rotation and revocation",
    "add multi-device view",
    "test expiry and failure paths"
  ],
  "conditional_tasks": [
    "if bearer tokens are used, add token revocation policy",
    "if multiple devices are supported, add session inventory task"
  ],
  "ordering_constraints": [
    "session creation only after authentication",
    "rotation before elevation of privilege"
  ],
  "split_conditions": [
    "split when different device classes have different lifetimes"
  ],
  "merge_conditions": [
    "merge when lifecycle is identical across channels"
  ],
  "required_validation": [
    "session issued after auth",
    "expired session denied",
    "revoked session denied",
    "logout works across devices per policy"
  ],
  "conditional_validation": [
    "device inventory visible if multi-device support is enabled"
  ],
  "evidence_expectations": [
    "rotation and revocation test evidence",
    "session lifecycle diagram",
    "audit trace for logout and revoke"
  ],
  "required_patterns": [
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-IDENTITY-PASSWORD-AUTHENTICATION",
    "SOL-AUTHORIZATION-ROLE-BASED-ACCESS",
    "SOL-CROSS-RATE-LIMITING"
  ],
  "incompatible_patterns": [
    "stateless implicit login without revocation story",
    "shared session across untrusted devices without isolation"
  ],
  "composition_notes": "Used by authorization and recovery flows. It must not infer privilege by itself.",
  "source_ids": [
    "OWASP_SESSION_MANAGEMENT_CHEATSHEET",
    "NIST_SP_800_63B",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "OWASP_SESSION_MANAGEMENT_CHEATSHEET",
    "NIST_SP_800_63B",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Manage authenticated state safely across devices and over time.

## Проблема

Applications need a bounded lifecycle for session state, including rotation and revocation, without leaking secrets.

## Когда применять

The application maintains state after authentication or uses bearer/session tokens.

## Когда не применять

Each request is independently authenticated with no retained client state.

## Пользовательские сценарии

- issue session
- rotate session
- logout
- revocation after security event
- multi-device session listing

## Инварианты

- session identifier is secret
- session expiry is explicit
- logout revokes local and/or server state
- authentication and authorization stay separate

## Архитектурная схема

This pattern uses explicit components: session issuer, session validator, revocation list or store, device/session registry, audit logger.

## Данные и состояния

- active
- expired
- revoked
- rotated
- multi-device

## Failure paths

- expired session
- revoked session
- unknown session
- rotation race
- store unavailable

## Security

- secure cookie or equivalent transport
- rotation on privilege change
- anti-fixation controls

## Privacy

- session metadata minimization
- no secret material in logs
- device labels optional and user-controlled

## Наблюдаемость

- active session count
- revocation count
- rotation count
- anomalous reuse signals

## Accessibility

- keyboard-accessible session controls
- clear logout confirmation
- accessible device list

## Варианты реализации

- server-side opaque sessions
- signed tokens with revocation store
- hybrid session tokens

## Trade-offs

- session lifetime
- rotation triggers
- device granularity
- revocation propagation strategy

## Anti-patterns

- logout only on client without revocation story
- session reuse after password reset without policy decision

## Декомпозиция задач

- design session lifecycle
- implement rotation and revocation
- add multi-device view
- test expiry and failure paths
- if bearer tokens are used, add token revocation policy
- if multiple devices are supported, add session inventory task

## Проверки

- session issued after auth
- expired session denied
- revoked session denied
- logout works across devices per policy
- device inventory visible if multi-device support is enabled

## Evidence expectations

- rotation and revocation test evidence
- session lifecycle diagram
- audit trace for logout and revoke

## Связанные паттерны

- SOL-CROSS-AUDIT-LOGGING
- SOL-IDENTITY-PASSWORD-AUTHENTICATION
- SOL-AUTHORIZATION-ROLE-BASED-ACCESS
- SOL-CROSS-RATE-LIMITING
- stateless implicit login without revocation story
- shared session across untrusted devices without isolation

## Источники

- OWASP_SESSION_MANAGEMENT_CHEATSHEET
- NIST_SP_800_63B
- OWASP_LOGGING_CHEATSHEET
