---
{
  "pattern_id": "SOL-MESSAGING-TRANSACTIONAL",
  "title": "Transactional Messaging",
  "category": "messaging",
  "version": "0.1.1",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Deliver one-off functional messages directly tied to a user action or system event.",
  "problem": "Transactional messages must avoid duplication, route correctly, and expose reliable delivery outcomes.",
  "applies_when": "The message is tied to a specific event or transaction and not a campaign.",
  "does_not_apply_when": "The message is a general newsletter or marketing campaign.",
  "prerequisites": [
    "message event",
    "recipient resolution",
    "template version",
    "provider boundary",
    "audit logging"
  ],
  "required_user_flows": [
    "create message from event",
    "resolve recipient",
    "send message",
    "record delivery outcome"
  ],
  "required_invariants": [
    "event determines message purpose",
    "template version fixed for send",
    "idempotency key preserved",
    "delivery status recorded",
    "one logical notification per agreed event/purpose/recipient/channel scope",
    "distinguish creation, provider acceptance, evidenced delivery and unknown outcome",
    "if business commit requires notification, persist its intent atomically or use equivalent durable mechanism"
  ],
  "required_components": [
    "event mapper",
    "template renderer",
    "provider adapter",
    "delivery tracker",
    "audit logger"
  ],
  "required_state": [
    "queued",
    "sent",
    "delivered",
    "temporary_failure",
    "permanent_failure",
    "bounced",
    "unknown_provider_outcome"
  ],
  "required_failure_paths": [
    "provider timeout",
    "temporary email failure",
    "permanent bounce",
    "duplicate event",
    "secret rendering failure",
    "provider acceptance followed by lost response",
    "duplicate event with distinct recipients",
    "worker interruption around provider call"
  ],
  "required_security": [
    "secret handling in templates",
    "provider boundary isolation",
    "no secret echo in logs"
  ],
  "required_privacy": [
    "recipient minimization",
    "redacted content in logs where needed",
    "respect suppression rules when applicable"
  ],
  "required_observability": [
    "send/delivery metrics",
    "retry counts",
    "bounce counts",
    "status timeline"
  ],
  "required_accessibility": [
    "plain-text equivalent where appropriate",
    "readable subject lines",
    "accessible notification content"
  ],
  "implementation_variants": [
    "sync send with async status callback",
    "outbox pattern with worker delivery",
    "queue-driven sender"
  ],
  "required_decisions": [
    "idempotency scope (event, purpose, recipient, channel)",
    "retry policy",
    "provider failover boundary",
    "template version pinning",
    "provider acceptance/delivery evidence and unknown-outcome policy"
  ],
  "safe_defaults": [
    "dedupe repeated events",
    "retry only retryable errors",
    "keep delivery audit trail",
    "reconcile unknown submission or replay only if provider contract permits; never claim unevidenced delivery"
  ],
  "forbidden_shortcuts": [
    "send without recipient resolution",
    "treat all failures as permanent",
    "ignore duplicate suppression",
    "equate provider acceptance with delivery",
    "blindly resend after a lost response or dedupe across distinct recipients"
  ],
  "anti_patterns": [
    "transactional and bulk messaging in one queue without policy separation",
    "claim exactly-once physical delivery from local dedupe or outbox"
  ],
  "required_tasks": [
    "model event-to-message mapping and scoped notification identity",
    "implement delivery worker",
    "add retry/dedupe and unknown-outcome handling",
    "test bounce and failure paths"
  ],
  "conditional_tasks": [
    "if provider callbacks exist, add signature verification task",
    "if business commit requires notification, test durable atomic intent and relay recovery"
  ],
  "ordering_constraints": [
    "resolve recipient before render",
    "render before send",
    "persist intent before dispatch where required; record evidenced provider status or unknown outcome"
  ],
  "split_conditions": [
    "split when provider boundary or consent model differs"
  ],
  "merge_conditions": [
    "merge only when the same recipient and retry contract applies"
  ],
  "required_validation": [
    "one logical notification per agreed event/purpose/recipient/channel",
    "duplicate event does not create another record or suppress a legitimate distinct recipient",
    "temporary failure retried",
    "permanent failure recorded",
    "lost provider response: explicit unknown; resend only after reconciliation or verified safe replay"
  ],
  "conditional_validation": [
    "callback signature validated if callbacks are used",
    "if business commit requires intent: rollback leaves neither committed; intent recoverable after commit; repeated relay does not create another logical notification"
  ],
  "evidence_expectations": [
    "delivery trace",
    "retry log",
    "bounce sample",
    "idempotency test output",
    "logical identity and evidence of provider acceptance versus delivery"
  ],
  "required_patterns": [
    "SOL-CROSS-IDEMPOTENCY",
    "SOL-CROSS-RETRY",
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-IDENTITY-PASSWORD-RECOVERY",
    "SOL-IDENTITY-EMAIL-VERIFICATION",
    "SOL-CROSS-RATE-LIMITING",
    "SOL-MESSAGING-BULK"
  ],
  "incompatible_patterns": [
    "SOL-MESSAGING-BULK"
  ],
  "composition_notes": "Used by recovery, verification, and payment confirmation. Keep separate from bulk campaigns.",
  "source_ids": [
    "RFC_5322",
    "RFC_8058",
    "OWASP_LOGGING_CHEATSHEET",
    "REF_TRANSACTIONAL_OUTBOX",
    "REF_IDEMPOTENT_APIS",
    "REF_RETRY_PATTERN"
  ],
  "last_reviewed": "2026-12-28",
  "sources": [
    "RFC_5322",
    "RFC_8058",
    "OWASP_LOGGING_CHEATSHEET",
    "REF_TRANSACTIONAL_OUTBOX",
    "REF_IDEMPOTENT_APIS",
    "REF_RETRY_PATTERN"
  ]
}
---

## Назначение

Deliver one-off functional messages directly tied to a user action or system event.

## Проблема

Transactional messages must avoid duplication, route correctly, and expose reliable delivery outcomes.

## Когда применять

The message is tied to a specific event or transaction and not a campaign.

## Когда не применять

The message is a general newsletter or marketing campaign.

## Пользовательские сценарии

- create message from event
- resolve recipient
- send message
- record delivery outcome

## Инварианты

- event determines message purpose
- template version fixed for send
- idempotency key preserved
- delivery status recorded
- one logical notification per agreed event/purpose/recipient/channel scope
- distinguish creation, provider acceptance, evidenced delivery and unknown outcome
- if business commit requires notification, persist its intent atomically or use equivalent durable mechanism

## Архитектурная схема

This pattern uses explicit components: event mapper, template renderer, provider adapter, delivery tracker, audit logger.

## Данные и состояния

- queued
- sent
- delivered
- temporary_failure
- permanent_failure
- bounced
- unknown_provider_outcome

## Failure paths

- provider timeout
- temporary email failure
- permanent bounce
- duplicate event
- secret rendering failure
- provider acceptance followed by lost response
- duplicate event with distinct recipients
- worker interruption around provider call

## Security

- secret handling in templates
- provider boundary isolation
- no secret echo in logs

## Privacy

- recipient minimization
- redacted content in logs where needed
- respect suppression rules when applicable

## Наблюдаемость

- send/delivery metrics
- retry counts
- bounce counts
- status timeline

## Accessibility

- plain-text equivalent where appropriate
- readable subject lines
- accessible notification content

## Варианты реализации

- sync send with async status callback
- outbox pattern with worker delivery
- queue-driven sender

## Trade-offs

- idempotency scope (event, purpose, recipient, channel)
- retry policy
- provider failover boundary
- template version pinning
- provider acceptance/delivery evidence and unknown-outcome policy

One event may have two lawful recipients. Each has a logical record. An outbox preserves intent but may relay more than once; provider acceptance is not evidence of physical delivery.

## Anti-patterns

- transactional and bulk messaging in one queue without policy separation
- claim exactly-once physical delivery from local dedupe or outbox
- send without recipient resolution
- treat all failures as permanent
- ignore duplicate suppression
- equate provider acceptance with delivery
- blindly resend after a lost response or dedupe across distinct recipients

## Декомпозиция задач

- model event-to-message mapping and scoped notification identity
- implement delivery worker
- add retry/dedupe and unknown-outcome handling
- test bounce and failure paths
- Conditional · if provider callbacks exist, add signature verification task
- Conditional · if business commit requires notification, test durable atomic intent and relay recovery

## Проверки

- one logical notification per agreed event/purpose/recipient/channel
- duplicate event does not create another record or suppress a legitimate distinct recipient
- temporary failure retried
- permanent failure recorded
- lost provider response: explicit unknown; resend only after reconciliation or verified safe replay
- Conditional · callback signature validated if callbacks are used
- Conditional · if business commit requires intent: rollback leaves neither committed; intent recoverable after commit; repeated relay does not create another logical notification

## Evidence expectations

- delivery trace
- retry log
- bounce sample
- idempotency test output
- logical identity and evidence of provider acceptance versus delivery

## Связанные паттерны

- SOL-CROSS-IDEMPOTENCY
- SOL-CROSS-RETRY
- SOL-CROSS-AUDIT-LOGGING
- SOL-IDENTITY-PASSWORD-RECOVERY
- SOL-IDENTITY-EMAIL-VERIFICATION
- SOL-CROSS-RATE-LIMITING
- SOL-MESSAGING-BULK
- campaign-style bulk delivery without consent model

## Источники

- RFC_5322
- RFC_8058
- OWASP_LOGGING_CHEATSHEET
- REF_TRANSACTIONAL_OUTBOX
- REF_IDEMPOTENT_APIS
- REF_RETRY_PATTERN
