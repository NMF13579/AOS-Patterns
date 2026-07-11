---
{
  "pattern_id": "SOL-MESSAGING-TRANSACTIONAL",
  "title": "Transactional Messaging",
  "category": "messaging",
  "version": "0.1.0",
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
    "delivery status recorded"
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
    "bounced"
  ],
  "required_failure_paths": [
    "provider timeout",
    "temporary email failure",
    "permanent bounce",
    "duplicate event",
    "secret rendering failure"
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
    "idempotency scope",
    "retry policy",
    "provider failover boundary",
    "template version pinning"
  ],
  "safe_defaults": [
    "dedupe repeated events",
    "retry only retryable errors",
    "keep delivery audit trail"
  ],
  "forbidden_shortcuts": [
    "send without recipient resolution",
    "treat all failures as permanent",
    "ignore duplicate suppression"
  ],
  "anti_patterns": [
    "transactional and bulk messaging in one queue without policy separation"
  ],
  "required_tasks": [
    "model event-to-message mapping",
    "implement delivery worker",
    "add retry/dedupe logic",
    "test bounce and failure paths"
  ],
  "conditional_tasks": [
    "if provider callbacks exist, add signature verification task"
  ],
  "ordering_constraints": [
    "resolve recipient before render",
    "render before send",
    "record status after provider response"
  ],
  "split_conditions": [
    "split when provider boundary or consent model differs"
  ],
  "merge_conditions": [
    "merge only when the same recipient and retry contract applies"
  ],
  "required_validation": [
    "message sent for one event only once",
    "duplicate event suppressed",
    "temporary failure retried",
    "permanent failure recorded"
  ],
  "conditional_validation": [
    "callback signature validated if callbacks are used"
  ],
  "evidence_expectations": [
    "delivery trace",
    "retry log",
    "bounce sample",
    "idempotency test output"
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
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "RFC_5322",
    "RFC_8058",
    "OWASP_LOGGING_CHEATSHEET"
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

## Архитектурная схема

This pattern uses explicit components: event mapper, template renderer, provider adapter, delivery tracker, audit logger.

## Данные и состояния

- queued
- sent
- delivered
- temporary_failure
- permanent_failure
- bounced

## Failure paths

- provider timeout
- temporary email failure
- permanent bounce
- duplicate event
- secret rendering failure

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

- idempotency scope
- retry policy
- provider failover boundary
- template version pinning

## Anti-patterns

- transactional and bulk messaging in one queue without policy separation

## Декомпозиция задач

- model event-to-message mapping
- implement delivery worker
- add retry/dedupe logic
- test bounce and failure paths
- if provider callbacks exist, add signature verification task

## Проверки

- message sent for one event only once
- duplicate event suppressed
- temporary failure retried
- permanent failure recorded
- callback signature validated if callbacks are used

## Evidence expectations

- delivery trace
- retry log
- bounce sample
- idempotency test output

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
