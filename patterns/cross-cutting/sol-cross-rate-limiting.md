---
{
  "pattern_id": "SOL-CROSS-RATE-LIMITING",
  "title": "Rate Limiting",
  "category": "cross-cutting",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Prevent abuse and protect dependencies by limiting request frequency or volume.",
  "problem": "Systems need a predictable response under load and attack without confusing denial with success.",
  "applies_when": "An action must be capped by user, IP, device, tenant, or other explicit key.",
  "does_not_apply_when": "The action is not attackable or there is no meaningful quota or abuse risk.",
  "prerequisites": [
    "policy scope",
    "identity or client key",
    "time window",
    "audit logging"
  ],
  "required_user_flows": [
    "accept within policy",
    "throttle over policy",
    "recover after window resets",
    "show safe feedback"
  ],
  "required_invariants": [
    "policy key explicit",
    "limit window explicit",
    "unknown policy fails closed",
    "throttle is observable"
  ],
  "required_components": [
    "policy store",
    "window counter or token bucket",
    "decision logger",
    "user-facing throttle response"
  ],
  "required_state": [
    "allowed",
    "throttled",
    "window reset",
    "policy missing"
  ],
  "required_failure_paths": [
    "counter store unavailable",
    "policy missing",
    "clock skew",
    "burst beyond threshold"
  ],
  "required_security": [
    "fail closed on uncertainty",
    "avoid bypass via alternate identifiers",
    "protect policy store"
  ],
  "required_privacy": [
    "avoid leaking exact thresholds where sensitive",
    "log aggregated events"
  ],
  "required_observability": [
    "throttle hits",
    "allowed volume",
    "policy misses"
  ],
  "required_accessibility": [
    "accessible throttle message",
    "clear retry-after guidance"
  ],
  "implementation_variants": [
    "token bucket",
    "sliding window",
    "fixed window"
  ],
  "required_decisions": [
    "limit key",
    "window size",
    "burst tolerance",
    "operator alert threshold"
  ],
  "safe_defaults": [
    "throttle on uncertainty",
    "return retry-after guidance",
    "centralize policy"
  ],
  "forbidden_shortcuts": [
    "disable limit when provider fails",
    "use client-side only throttling"
  ],
  "anti_patterns": [
    "throttle hidden inside business logic without explicit policy"
  ],
  "required_tasks": [
    "define policy keys",
    "implement counter backend",
    "wire throttle response",
    "test bypass attempts"
  ],
  "conditional_tasks": [
    "if multiple actions are rate limited, create separate policy scope tasks"
  ],
  "ordering_constraints": [
    "check limit before expensive work"
  ],
  "split_conditions": [
    "split when limits differ by action type or tenant"
  ],
  "merge_conditions": [
    "merge only when same policy key and response semantics apply"
  ],
  "required_validation": [
    "in-limit request allowed",
    "over-limit request throttled",
    "reset restores access",
    "store failure fails closed"
  ],
  "conditional_validation": [
    "retry-after header validated if exposed"
  ],
  "evidence_expectations": [
    "throttle test logs",
    "policy record",
    "observability trace"
  ],
  "required_patterns": [
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-IDENTITY-PASSWORD-AUTHENTICATION",
    "SOL-IDENTITY-PASSWORD-RECOVERY",
    "SOL-IDENTITY-EMAIL-VERIFICATION",
    "SOL-MESSAGING-BULK"
  ],
  "incompatible_patterns": [
    "unbounded retry loop",
    "throttle policy hidden from operators"
  ],
  "composition_notes": "Used by authentication, recovery, verification, and bulk messaging.",
  "source_ids": [
    "RFC_6585",
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "RFC_6585",
    "OWASP_AUTHENTICATION_CHEATSHEET",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Prevent abuse and protect dependencies by limiting request frequency or volume.

## Проблема

Systems need a predictable response under load and attack without confusing denial with success.

## Когда применять

An action must be capped by user, IP, device, tenant, or other explicit key.

## Когда не применять

The action is not attackable or there is no meaningful quota or abuse risk.

## Пользовательские сценарии

- accept within policy
- throttle over policy
- recover after window resets
- show safe feedback

## Инварианты

- policy key explicit
- limit window explicit
- unknown policy fails closed
- throttle is observable

## Архитектурная схема

This pattern uses explicit components: policy store, window counter or token bucket, decision logger, user-facing throttle response.

## Данные и состояния

- allowed
- throttled
- window reset
- policy missing

## Failure paths

- counter store unavailable
- policy missing
- clock skew
- burst beyond threshold

## Security

- fail closed on uncertainty
- avoid bypass via alternate identifiers
- protect policy store

## Privacy

- avoid leaking exact thresholds where sensitive
- log aggregated events

## Наблюдаемость

- throttle hits
- allowed volume
- policy misses

## Accessibility

- accessible throttle message
- clear retry-after guidance

## Варианты реализации

- token bucket
- sliding window
- fixed window

## Trade-offs

- limit key
- window size
- burst tolerance
- operator alert threshold

## Anti-patterns

- throttle hidden inside business logic without explicit policy

## Декомпозиция задач

- define policy keys
- implement counter backend
- wire throttle response
- test bypass attempts
- if multiple actions are rate limited, create separate policy scope tasks

## Проверки

- in-limit request allowed
- over-limit request throttled
- reset restores access
- store failure fails closed
- retry-after header validated if exposed

## Evidence expectations

- throttle test logs
- policy record
- observability trace

## Связанные паттерны

- SOL-CROSS-AUDIT-LOGGING
- SOL-IDENTITY-PASSWORD-AUTHENTICATION
- SOL-IDENTITY-PASSWORD-RECOVERY
- SOL-IDENTITY-EMAIL-VERIFICATION
- SOL-MESSAGING-BULK
- unbounded retry loop
- throttle policy hidden from operators

## Источники

- RFC_6585
- OWASP_AUTHENTICATION_CHEATSHEET
- OWASP_LOGGING_CHEATSHEET
