---
{
  "pattern_id": "SOL-CROSS-IDEMPOTENCY",
  "title": "Idempotency",
  "category": "cross-cutting",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Prevent duplicate side effects when a client or worker repeats a request.",
  "problem": "Distributed systems often retry, and the application must preserve correctness when that happens.",
  "applies_when": "A request or job may be repeated due to retries or uncertain delivery.",
  "does_not_apply_when": "The operation is intentionally non-repeatable and the caller accepts duplicates.",
  "prerequisites": [
    "stable idempotency key",
    "dedupe store",
    "scope definition",
    "audit logging"
  ],
  "required_user_flows": [
    "submit request with key",
    "repeat same request",
    "reject mismatched replay",
    "return stable result"
  ],
  "required_invariants": [
    "same key same effect",
    "different payload same key rejected or flagged",
    "scope explicit",
    "TTL explicit"
  ],
  "required_components": [
    "idempotency key parser",
    "dedupe store",
    "result cache",
    "conflict detector"
  ],
  "required_state": [
    "new",
    "seen",
    "cached result",
    "conflict",
    "expired key"
  ],
  "required_failure_paths": [
    "dedupe store unavailable",
    "expired key",
    "key collision",
    "payload mismatch"
  ],
  "required_security": [
    "unpredictable keys where client-generated",
    "scope isolation",
    "tamper-resistant storage"
  ],
  "required_privacy": [
    "avoid logging full keys if sensitive",
    "limit stored result data"
  ],
  "required_observability": [
    "dedupe hit rate",
    "collision rate",
    "cache expiration count"
  ],
  "required_accessibility": [
    "clear duplicate submission feedback",
    "simple retry guidance"
  ],
  "implementation_variants": [
    "store result hash",
    "store full response for replay",
    "store operation outcome only"
  ],
  "required_decisions": [
    "key scope",
    "retention window",
    "conflict response",
    "storage format"
  ],
  "safe_defaults": [
    "fail closed on conflict",
    "same key same outcome",
    "bounded retention"
  ],
  "forbidden_shortcuts": [
    "assume retries are harmless",
    "reuse a key across unrelated operations"
  ],
  "anti_patterns": [
    "dedupe only in the UI",
    "treat all repeats as success without validation"
  ],
  "required_tasks": [
    "define idempotency scope",
    "implement key store",
    "add conflict tests",
    "validate replay behavior"
  ],
  "conditional_tasks": [
    "if provider callbacks repeat, add callback dedupe task"
  ],
  "ordering_constraints": [
    "dedupe before side effect",
    "store outcome before ack"
  ],
  "split_conditions": [
    "split when side effects and scopes differ"
  ],
  "merge_conditions": [
    "merge only when outcome and scope semantics are identical"
  ],
  "required_validation": [
    "repeat request stable",
    "mismatch rejected",
    "expired key treated correctly",
    "store failure fails closed"
  ],
  "conditional_validation": [
    "callback replay covered if callbacks exist"
  ],
  "evidence_expectations": [
    "duplicate submission tests",
    "scope matrix",
    "conflict handling evidence"
  ],
  "required_patterns": [
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-MESSAGING-TRANSACTIONAL",
    "SOL-MESSAGING-BULK",
    "SOL-CROSS-RETRY"
  ],
  "incompatible_patterns": [
    "replaying non-idempotent side effects without dedupe contract"
  ],
  "composition_notes": "Required for transactional and bulk messaging and useful for recovery flows.",
  "source_ids": [
    "RFC_9110",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "RFC_9110",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Prevent duplicate side effects when a client or worker repeats a request.

## Проблема

Distributed systems often retry, and the application must preserve correctness when that happens.

## Когда применять

A request or job may be repeated due to retries or uncertain delivery.

## Когда не применять

The operation is intentionally non-repeatable and the caller accepts duplicates.

## Пользовательские сценарии

- submit request with key
- repeat same request
- reject mismatched replay
- return stable result

## Инварианты

- same key same effect
- different payload same key rejected or flagged
- scope explicit
- TTL explicit

## Архитектурная схема

This pattern uses explicit components: idempotency key parser, dedupe store, result cache, conflict detector.

## Данные и состояния

- new
- seen
- cached result
- conflict
- expired key

## Failure paths

- dedupe store unavailable
- expired key
- key collision
- payload mismatch

## Security

- unpredictable keys where client-generated
- scope isolation
- tamper-resistant storage

## Privacy

- avoid logging full keys if sensitive
- limit stored result data

## Наблюдаемость

- dedupe hit rate
- collision rate
- cache expiration count

## Accessibility

- clear duplicate submission feedback
- simple retry guidance

## Варианты реализации

- store result hash
- store full response for replay
- store operation outcome only

## Trade-offs

- key scope
- retention window
- conflict response
- storage format

## Anti-patterns

- dedupe only in the UI
- treat all repeats as success without validation

## Декомпозиция задач

- define idempotency scope
- implement key store
- add conflict tests
- validate replay behavior
- if provider callbacks repeat, add callback dedupe task

## Проверки

- repeat request stable
- mismatch rejected
- expired key treated correctly
- store failure fails closed
- callback replay covered if callbacks exist

## Evidence expectations

- duplicate submission tests
- scope matrix
- conflict handling evidence

## Связанные паттерны

- SOL-CROSS-AUDIT-LOGGING
- SOL-MESSAGING-TRANSACTIONAL
- SOL-MESSAGING-BULK
- SOL-CROSS-RETRY
- replaying non-idempotent side effects without dedupe contract

## Источники

- RFC_9110
- OWASP_LOGGING_CHEATSHEET
