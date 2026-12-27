---
{
  "pattern_id": "SOL-CROSS-IDEMPOTENCY",
  "title": "Idempotency",
  "category": "cross-cutting",
  "version": "0.1.1",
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
    "Within the retention window, the same scoped key and equivalent request have one effect and a recoverable outcome.",
    "Reject changed significant data with the same key; preserve the original outcome.",
    "scope explicit",
    "TTL explicit",
    "For local writes, atomically commit effect and recoverable dedupe outcome; enforce exclusive ownership for concurrent requests.",
    "For external effects, reconcile unknown outcomes or replay only under a verified safe contract."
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
    "expired key",
    "in progress",
    "unknown external outcome (when applicable)"
  ],
  "required_failure_paths": [
    "dedupe store unavailable",
    "expired key",
    "key collision",
    "payload mismatch",
    "concurrent same-key requests",
    "crash before commit or lost response after commit",
    "unknown external outcome, if applicable"
  ],
  "required_security": [
    "unpredictable keys where client-generated",
    "scope isolation",
    "tamper-resistant storage",
    "For protected results, check current authorization before replay; a key is not permission."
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
    "store result hash if outcome remains recoverable",
    "store full response for replay",
    "store operation outcome only",
    "reuse a uniquely keyed business record with atomic outcome recovery"
  ],
  "required_decisions": [
    "key scope",
    "retention window",
    "conflict response",
    "storage format",
    "significant request equivalence and in-progress response",
    "external recovery boundary, if applicable"
  ],
  "safe_defaults": [
    "fail closed on conflict",
    "same authorized scoped request recovers the prior outcome",
    "bounded retention"
  ],
  "forbidden_shortcuts": [
    "assume retries are harmless",
    "reuse a key across unrelated operations",
    "non-atomic check-then-act or blind repeat after a lost response"
  ],
  "anti_patterns": [
    "dedupe only in the UI",
    "treat all repeats as success without validation",
    "effect and dedupe marker committed separately without recovery"
  ],
  "required_tasks": [
    "define idempotency scope and significant request equivalence",
    "implement atomic key/effect/outcome handling",
    "add conflict, concurrent and crash tests",
    "validate replay behavior"
  ],
  "conditional_tasks": [
    "if provider callbacks repeat, add callback dedupe task",
    "if an external effect may succeed without a response, define safe recovery"
  ],
  "ordering_constraints": [
    "authorize scope and atomically claim or find key before effect",
    "commit recoverable local outcome with effect before ack; external recovery separately"
  ],
  "split_conditions": [
    "split when side effects and scopes differ"
  ],
  "merge_conditions": [
    "merge only when outcome and scope semantics are identical"
  ],
  "required_validation": [
    "repeat request stable",
    "mismatch rejected; original outcome unchanged",
    "expired key treated correctly",
    "store failure fails closed",
    "concurrent same-key requests produce one effect and stable outcome or explicit in-progress state",
    "interruption before commit leaves no partial effect; lost response after commit recovers original outcome",
    "for protected results, revoked requester cannot read cached outcome"
  ],
  "conditional_validation": [
    "callback replay covered if callbacks exist",
    "unknown external outcome: reconcile or safely replay; otherwise retain unknown without blind repeat"
  ],
  "evidence_expectations": [
    "duplicate submission tests",
    "scope matrix",
    "conflict handling evidence",
    "concurrency/interruption traces with effect count and result identity"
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
    "OWASP_LOGGING_CHEATSHEET",
    "REF_IDEMPOTENT_APIS",
    "OWASP_ACCESS_CONTROL_CHEATSHEET"
  ],
  "last_reviewed": "2026-12-28",
  "sources": [
    "RFC_9110",
    "OWASP_LOGGING_CHEATSHEET",
    "REF_IDEMPOTENT_APIS",
    "OWASP_ACCESS_CONTROL_CHEATSHEET"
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

- Within the retention window, the same scoped key and equivalent request have one effect and a recoverable outcome.
- Reject changed significant data with the same key; preserve the original outcome.
- scope explicit
- TTL explicit
- For local writes, atomically commit effect and recoverable dedupe outcome; enforce exclusive ownership for concurrent requests.
- For external effects, reconcile unknown outcomes or replay only under a verified safe contract.

## Архитектурная схема

This pattern uses explicit components: idempotency key parser, dedupe store, result cache, conflict detector.

## Данные и состояния

- new
- seen
- cached result
- conflict
- expired key
- in progress
- unknown external outcome (when applicable)

## Failure paths

- dedupe store unavailable
- expired key
- key collision
- payload mismatch
- concurrent same-key requests
- crash before commit or lost response after commit
- unknown external outcome, if applicable

## Security

- unpredictable keys where client-generated
- scope isolation
- tamper-resistant storage
- For protected results, check current authorization before replay; a key is not permission.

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

- store result hash if outcome remains recoverable
- store full response for replay
- store operation outcome only
- reuse a uniquely keyed business record with atomic outcome recovery

## Trade-offs

- key scope
- retention window
- conflict response
- storage format
- significant request equivalence and in-progress response
- external recovery boundary, if applicable

A lost response after commit recovers the original outcome; an exclusive claim or equivalent storage constraint prevents a second concurrent effect. A result hash is useful only if the outcome is recoverable.

## Anti-patterns

- dedupe only in the UI
- treat all repeats as success without validation
- effect and dedupe marker committed separately without recovery
- assume retries are harmless
- reuse a key across unrelated operations
- non-atomic check-then-act or blind repeat after a lost response

## Декомпозиция задач

- define idempotency scope and significant request equivalence
- implement atomic key/effect/outcome handling
- add conflict, concurrent and crash tests
- validate replay behavior
- Conditional · if provider callbacks repeat, add callback dedupe task
- Conditional · if an external effect may succeed without a response, define safe recovery

## Проверки

- repeat request stable
- mismatch rejected; original outcome unchanged
- expired key treated correctly
- store failure fails closed
- concurrent same-key requests produce one effect and stable outcome or explicit in-progress state
- interruption before commit leaves no partial effect; lost response after commit recovers original outcome
- for protected results, revoked requester cannot read cached outcome
- Conditional · callback replay covered if callbacks exist
- Conditional · unknown external outcome: reconcile or safely replay; otherwise retain unknown without blind repeat

## Evidence expectations

- duplicate submission tests
- scope matrix
- conflict handling evidence
- concurrency/interruption traces with effect count and result identity

## Связанные паттерны

- SOL-CROSS-AUDIT-LOGGING
- SOL-MESSAGING-TRANSACTIONAL
- SOL-MESSAGING-BULK
- SOL-CROSS-RETRY
- replaying non-idempotent side effects without dedupe contract

## Источники

- RFC_9110
- OWASP_LOGGING_CHEATSHEET
- REF_IDEMPOTENT_APIS
- OWASP_ACCESS_CONTROL_CHEATSHEET
