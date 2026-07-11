---
{
  "pattern_id": "SOL-AUTHORIZATION-ROLE-BASED-ACCESS",
  "title": "Role-Based Access Control",
  "category": "authorization",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Decide what an authenticated user is allowed to do.",
  "problem": "Applications need an explicit authorization layer that does not leak into authentication or business logic.",
  "applies_when": "A user must be allowed or denied access to a resource, operation, or admin capability.",
  "does_not_apply_when": "There are no protected resources or permissions are globally public.",
  "prerequisites": [
    "authenticated principal",
    "role catalog",
    "permission mapping",
    "audit logging"
  ],
  "required_user_flows": [
    "evaluate permission",
    "deny unauthorized access",
    "grant authorized access",
    "audit decision"
  ],
  "required_invariants": [
    "deny by default",
    "authorization follows authentication",
    "role changes are observable",
    "decision inputs are explicit"
  ],
  "required_components": [
    "role store",
    "permission mapper",
    "policy evaluator",
    "decision audit logger"
  ],
  "required_state": [
    "authorized",
    "denied",
    "pending review",
    "role updated"
  ],
  "required_failure_paths": [
    "missing role",
    "stale role",
    "policy backend unavailable",
    "conflicting permission"
  ],
  "required_security": [
    "least privilege",
    "server-side enforcement",
    "no client-trusted permissions"
  ],
  "required_privacy": [
    "avoid exposing internal policy names to users",
    "redact audit details where unnecessary"
  ],
  "required_observability": [
    "deny rate",
    "role change events",
    "policy evaluation outcomes"
  ],
  "required_accessibility": [
    "clear denial message",
    "consistent focus behavior on access denied page"
  ],
  "implementation_variants": [
    "RBAC",
    "RBAC plus scoped permissions",
    "hybrid RBAC and ABAC"
  ],
  "required_decisions": [
    "role granularity",
    "permission naming",
    "admin escalation policy"
  ],
  "safe_defaults": [
    "deny on missing decision context",
    "centralize authorization checks"
  ],
  "forbidden_shortcuts": [
    "trust front-end hidden fields for permissions",
    "conflate authentication and authorization"
  ],
  "anti_patterns": [
    "role checks scattered across UI only",
    "access granted because a user is logged in"
  ],
  "required_tasks": [
    "model roles and permissions",
    "build policy evaluator",
    "wire denial logging",
    "add regression tests"
  ],
  "conditional_tasks": [
    "if admin escalation exists, add approval checkpoint task"
  ],
  "ordering_constraints": [
    "authenticate before authorization",
    "policy evaluation before action execution"
  ],
  "split_conditions": [
    "split when resource types require distinct policy engines"
  ],
  "merge_conditions": [
    "merge only when the same policy engine and state model apply"
  ],
  "required_validation": [
    "authorized access granted",
    "unauthorized access denied",
    "role change reflected",
    "audit event emitted"
  ],
  "conditional_validation": [
    "escalation policy validated if present"
  ],
  "evidence_expectations": [
    "authorization matrix",
    "deny/allow regression tests",
    "audit sample"
  ],
  "required_patterns": [
    "SOL-IDENTITY-SESSION-MANAGEMENT",
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-IDENTITY-PASSWORD-AUTHENTICATION",
    "SOL-IDENTITY-SESSION-MANAGEMENT"
  ],
  "incompatible_patterns": [
    "implicit allow based on route guesswork",
    "authorization embedded in login step"
  ],
  "composition_notes": "Depends on session management and must never be used as a login substitute.",
  "source_ids": [
    "OWASP_ACCESS_CONTROL_CHEATSHEET",
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "OWASP_ACCESS_CONTROL_CHEATSHEET",
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Decide what an authenticated user is allowed to do.

## Проблема

Applications need an explicit authorization layer that does not leak into authentication or business logic.

## Когда применять

A user must be allowed or denied access to a resource, operation, or admin capability.

## Когда не применять

There are no protected resources or permissions are globally public.

## Пользовательские сценарии

- evaluate permission
- deny unauthorized access
- grant authorized access
- audit decision

## Инварианты

- deny by default
- authorization follows authentication
- role changes are observable
- decision inputs are explicit

## Архитектурная схема

This pattern uses explicit components: role store, permission mapper, policy evaluator, decision audit logger.

## Данные и состояния

- authorized
- denied
- pending review
- role updated

## Failure paths

- missing role
- stale role
- policy backend unavailable
- conflicting permission

## Security

- least privilege
- server-side enforcement
- no client-trusted permissions

## Privacy

- avoid exposing internal policy names to users
- redact audit details where unnecessary

## Наблюдаемость

- deny rate
- role change events
- policy evaluation outcomes

## Accessibility

- clear denial message
- consistent focus behavior on access denied page

## Варианты реализации

- RBAC
- RBAC plus scoped permissions
- hybrid RBAC and ABAC

## Trade-offs

- role granularity
- permission naming
- admin escalation policy

## Anti-patterns

- role checks scattered across UI only
- access granted because a user is logged in

## Декомпозиция задач

- model roles and permissions
- build policy evaluator
- wire denial logging
- add regression tests
- if admin escalation exists, add approval checkpoint task

## Проверки

- authorized access granted
- unauthorized access denied
- role change reflected
- audit event emitted
- escalation policy validated if present

## Evidence expectations

- authorization matrix
- deny/allow regression tests
- audit sample

## Связанные паттерны

- SOL-IDENTITY-SESSION-MANAGEMENT
- SOL-CROSS-AUDIT-LOGGING
- SOL-IDENTITY-PASSWORD-AUTHENTICATION
- SOL-IDENTITY-SESSION-MANAGEMENT
- implicit allow based on route guesswork
- authorization embedded in login step

## Источники

- OWASP_ACCESS_CONTROL_CHEATSHEET
- OWASP_AUTHENTICATION_CHEATSHEET
- OWASP_LOGGING_CHEATSHEET
