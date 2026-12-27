---
{
  "pattern_id": "SOL-CROSS-RETRY",
  "title": "Retry",
  "category": "cross-cutting",
  "version": "0.1.1",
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
    "bound total attempts including initial try and elapsed time/deadline; one policy owns the budget across layers",
    "retryable class explicit",
    "jitter or spread used where needed",
    "terminal state visible",
    "timeout may follow a successful effect: replay only if safe or after reconciliation",
    "budget exhaustion stops retries but does not prove an unknown effect failed"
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
    "dead-lettered",
    "unknown outcome (reconciliation needed)"
  ],
  "required_failure_paths": [
    "retry budget exhausted",
    "classifier error",
    "dependency down",
    "clock or scheduler failure",
    "lost response after successful effect",
    "nested retry budgets",
    "restart during persistent retry"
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
    "budget size including time/deadline and ownership across layers",
    "backoff curve",
    "jitter policy",
    "terminal sink",
    "safe replay or reconciliation policy for uncertain effects"
  ],
  "safe_defaults": [
    "bounded attempts",
    "jittered backoff",
    "do not retry permanent failures",
    "do not dispatch outside remaining budget; bound attempt timeout where possible"
  ],
  "forbidden_shortcuts": [
    "retry forever",
    "retry without classifying error",
    "treat timeout as proof of non-execution",
    "multiply retry budgets across layers"
  ],
  "anti_patterns": [
    "retries hidden from observability",
    "retries that amplify load spikes"
  ],
  "required_tasks": [
    "classify failure types and unknown outcomes",
    "implement backoff",
    "add shared attempt/time budget guard",
    "test transient and permanent failures"
  ],
  "conditional_tasks": [
    "if queued delivery exists, add dead-letter handling",
    "if retries survive restart, persist count, deadline and next eligible time"
  ],
  "ordering_constraints": [
    "classify before retry",
    "confirm safe replay and remaining budget before dispatch",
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
    "retry logs visible",
    "timeout after possible effect: no repeat without reconciliation or safe-replay contract",
    "total attempts or deadline exhausted: no further dispatch across layers; unknown outcome remains unknown"
  ],
  "conditional_validation": [
    "dead-letter handling validated if used",
    "persistent retry retains count, deadline and delay after restart"
  ],
  "evidence_expectations": [
    "retry matrix",
    "backoff evidence",
    "terminal failure proof",
    "lost-response and cross-layer budget trace"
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
    "OWASP_LOGGING_CHEATSHEET",
    "REF_RETRY_PATTERN",
    "RFC_9110"
  ],
  "last_reviewed": "2026-12-28",
  "sources": [
    "RFC_6585",
    "OWASP_LOGGING_CHEATSHEET",
    "REF_RETRY_PATTERN",
    "RFC_9110"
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

- bound total attempts including initial try and elapsed time/deadline; one policy owns the budget across layers
- retryable class explicit
- jitter or spread used where needed
- terminal state visible
- timeout may follow a successful effect: replay only if safe or after reconciliation
- budget exhaustion stops retries but does not prove an unknown effect failed

## Архитектурная схема

This pattern uses explicit components: failure classifier, retry scheduler, backoff policy, dead-letter or terminal sink.

## Данные и состояния

- pending retry
- retrying
- succeeded
- terminal failure
- dead-lettered
- unknown outcome (reconciliation needed)

## Failure paths

- retry budget exhausted
- classifier error
- dependency down
- clock or scheduler failure
- lost response after successful effect
- nested retry budgets
- restart during persistent retry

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

- budget size including time/deadline and ownership across layers
- backoff curve
- jitter policy
- terminal sink
- safe replay or reconciliation policy for uncertain effects

A timeout can follow a successful mutation. Account for the attempt and remaining deadline; reconcile or reuse a verified safe identity instead of an unqualified new mutation.

## Anti-patterns

- retries hidden from observability
- retries that amplify load spikes
- retry forever
- retry without classifying error
- treat timeout as proof of non-execution
- multiply retry budgets across layers

## Декомпозиция задач

- classify failure types and unknown outcomes
- implement backoff
- add shared attempt/time budget guard
- test transient and permanent failures
- Conditional · if queued delivery exists, add dead-letter handling
- Conditional · if retries survive restart, persist count, deadline and next eligible time

## Проверки

- transient failure retried
- permanent failure not retried
- budget exhausted stops
- retry logs visible
- timeout after possible effect: no repeat without reconciliation or safe-replay contract
- total attempts or deadline exhausted: no further dispatch across layers; unknown outcome remains unknown
- Conditional · dead-letter handling validated if used
- Conditional · persistent retry retains count, deadline and delay after restart

## Evidence expectations

- retry matrix
- backoff evidence
- terminal failure proof
- lost-response and cross-layer budget trace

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
- REF_RETRY_PATTERN
- RFC_9110
