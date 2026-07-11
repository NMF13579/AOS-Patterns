---
{
  "pattern_id": "SOL-CROSS-RETRY",
  "title": "Retry",
  "category": "cross-cutting",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Recover from transient errors without hiding failure or causing duplicate effects.",
  "problem": "Applications need a policy for temporary failures that preserves correctness and avoids overload.",
  "applies_when": "A dependency or operation may fail transiently and later succeed.",
  "does_not_apply_when": "The error is permanent or the operation has already been completed.",
  "prerequisites": [
    "failure classification",
    "retry budget",
    "backoff policy",
    "audit logging"
  ],
  "required_user_flows": [
    "classify error",
    "retry with backoff",
    "stop after budget",
    "surface terminal failure"
  ],
  "required_invariants": [
    "retry budget explicit",
    "retryable class explicit",
    "jitter or spread used where needed",
    "terminal state visible"
  ],
  "required_components": [
    "failure classifier",
    "retry scheduler",
    "backoff policy",
    "dead-letter or terminal sink"
  ],
  "required_state": [
    "pending retry",
    "retrying",
    "succeeded",
    "terminal failure",
    "dead-lettered"
  ],
  "required_failure_paths": [
    "retry budget exhausted",
    "classifier error",
    "dependency down",
    "clock or scheduler failure"
  ],
  "required_security": [
    "retry does not bypass auth or consent",
    "avoid retry storms"
  ],
  "required_privacy": [
    "redact sensitive payloads in retry logs"
  ],
  "required_observability": [
    "retry count",
    "delay distribution",
    "terminal failure count"
  ],
  "required_accessibility": [
    "clear user feedback when work is pending retry"
  ],
  "implementation_variants": [
    "immediate retry",
    "scheduled retry",
    "queue redrive"
  ],
  "required_decisions": [
    "budget size",
    "backoff curve",
    "jitter policy",
    "terminal sink"
  ],
  "safe_defaults": [
    "bounded attempts",
    "jittered backoff",
    "do not retry permanent failures"
  ],
  "forbidden_shortcuts": [
    "retry forever",
    "retry without classifying error"
  ],
  "anti_patterns": [
    "retries hidden from observability",
    "reties that amplify load spikes"
  ],
  "required_tasks": [
    "classify failure types",
    "implement backoff",
    "add budget guard",
    "test transient and permanent failures"
  ],
  "conditional_tasks": [
    "if queued delivery exists, add dead-letter handling"
  ],
  "ordering_constraints": [
    "classify before retry",
    "stop on terminal classification"
  ],
  "split_conditions": [
    "split when different channels or dependencies have distinct policies"
  ],
  "merge_conditions": [
    "merge only when budget and failure classes match"
  ],
  "required_validation": [
    "transient failure retried",
    "permanent failure not retried",
    "budget exhausted stops",
    "retry logs visible"
  ],
  "conditional_validation": [
    "dead-letter handling validated if used"
  ],
  "evidence_expectations": [
    "retry matrix",
    "backoff evidence",
    "terminal failure proof"
  ],
  "required_patterns": [
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-CROSS-IDEMPOTENCY",
    "SOL-MESSAGING-TRANSACTIONAL",
    "SOL-MESSAGING-BULK"
  ],
  "incompatible_patterns": [
    "infinite retry loop",
    "retrying non-retryable validation failure"
  ],
  "composition_notes": "Pairs with idempotency for safety and with messaging for delivery robustness.",
  "source_ids": [
    "RFC_6585",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "RFC_6585",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Recover from transient errors without hiding failure or causing duplicate effects.

## Проблема

Applications need a policy for temporary failures that preserves correctness and avoids overload.

## Когда применять

A dependency or operation may fail transiently and later succeed.

## Когда не применять

The error is permanent or the operation has already been completed.

## Пользовательские сценарии

- classify error
- retry with backoff
- stop after budget
- surface terminal failure

## Инварианты

- retry budget explicit
- retryable class explicit
- jitter or spread used where needed
- terminal state visible

## Архитектурная схема

This pattern uses explicit components: failure classifier, retry scheduler, backoff policy, dead-letter or terminal sink.

## Данные и состояния

- pending retry
- retrying
- succeeded
- terminal failure
- dead-lettered

## Failure paths

- retry budget exhausted
- classifier error
- dependency down
- clock or scheduler failure

## Security

- retry does not bypass auth or consent
- avoid retry storms

## Privacy

- redact sensitive payloads in retry logs

## Наблюдаемость

- retry count
- delay distribution
- terminal failure count

## Accessibility

- clear user feedback when work is pending retry

## Варианты реализации

- immediate retry
- scheduled retry
- queue redrive

## Trade-offs

- budget size
- backoff curve
- jitter policy
- terminal sink

## Anti-patterns

- retries hidden from observability
- reties that amplify load spikes

## Декомпозиция задач

- classify failure types
- implement backoff
- add budget guard
- test transient and permanent failures
- if queued delivery exists, add dead-letter handling

## Проверки

- transient failure retried
- permanent failure not retried
- budget exhausted stops
- retry logs visible
- dead-letter handling validated if used

## Evidence expectations

- retry matrix
- backoff evidence
- terminal failure proof

## Связанные паттерны

- SOL-CROSS-AUDIT-LOGGING
- SOL-CROSS-IDEMPOTENCY
- SOL-MESSAGING-TRANSACTIONAL
- SOL-MESSAGING-BULK
- infinite retry loop
- retrying non-retryable validation failure

## Источники

- RFC_6585
- OWASP_LOGGING_CHEATSHEET
