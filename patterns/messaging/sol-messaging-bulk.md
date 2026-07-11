---
{
  "pattern_id": "SOL-MESSAGING-BULK",
  "title": "Bulk Messaging",
  "category": "messaging",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Send informational or marketing campaigns to a governed audience safely.",
  "problem": "Bulk delivery needs consent management, stopping controls, duplicate suppression, and recovery paths.",
  "applies_when": "The message is sent to many recipients under a campaign lifecycle.",
  "does_not_apply_when": "The message is a one-off event-driven transaction.",
  "prerequisites": [
    "confirmed sending basis",
    "suppression list",
    "user preferences",
    "campaign lifecycle",
    "audit logging"
  ],
  "required_user_flows": [
    "confirm campaign basis",
    "select audience",
    "batch send",
    "pause or stop campaign",
    "review analytics"
  ],
  "required_invariants": [
    "consent or lawful basis explicit",
    "suppression list wins over campaign audience",
    "duplicate suppression enabled",
    "stop command honored quickly"
  ],
  "required_components": [
    "campaign service",
    "audience resolver",
    "suppression list",
    "batch sender",
    "analytics tracker",
    "audit logger"
  ],
  "required_state": [
    "draft",
    "scheduled",
    "running",
    "paused",
    "stopped",
    "completed",
    "failed"
  ],
  "required_failure_paths": [
    "bounce spike",
    "complaint signal",
    "partial batch failure",
    "stop while running",
    "provider outage"
  ],
  "required_security": [
    "access control for campaign edits",
    "rate limit enforcement",
    "secure handling of recipient data"
  ],
  "required_privacy": [
    "respect unsubscribe choice",
    "minimize retention",
    "protect suppression list"
  ],
  "required_observability": [
    "send rate",
    "bounce rate",
    "complaint rate",
    "suppression hits",
    "stop latency"
  ],
  "required_accessibility": [
    "accessible campaign controls",
    "readable recipient preview",
    "clear stop/pause actions"
  ],
  "implementation_variants": [
    "scheduled batch job",
    "queue-fed fanout",
    "segment-per-batch delivery"
  ],
  "required_decisions": [
    "batch size",
    "retry policy",
    "suppression retention",
    "campaign stop semantics"
  ],
  "safe_defaults": [
    "respect suppression list first",
    "stop on complaint thresholds",
    "throttle to provider limits"
  ],
  "forbidden_shortcuts": [
    "reuse transactional path without consent model",
    "ignore unsubscribed users"
  ],
  "anti_patterns": [
    "campaigns that cannot be paused",
    "mass mail with no suppression layer"
  ],
  "required_tasks": [
    "design campaign lifecycle",
    "implement suppression checks",
    "add batching and retry",
    "test stop and complaint handling"
  ],
  "conditional_tasks": [
    "if unsubscribe is available, add one-click unsubscribe handling"
  ],
  "ordering_constraints": [
    "check suppression before each send",
    "pause/stop before next batch"
  ],
  "split_conditions": [
    "split by channel or consent basis"
  ],
  "merge_conditions": [
    "merge only when lifecycle and suppression rules match"
  ],
  "required_validation": [
    "suppression respected",
    "stop command halts delivery",
    "duplicate recipients suppressed",
    "retry bounded"
  ],
  "conditional_validation": [
    "unsubscribe signals validated if supported"
  ],
  "evidence_expectations": [
    "campaign run log",
    "suppression evidence",
    "stop/complaint handling trace"
  ],
  "required_patterns": [
    "SOL-CROSS-RATE-LIMITING",
    "SOL-CROSS-IDEMPOTENCY",
    "SOL-CROSS-RETRY",
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-MESSAGING-TRANSACTIONAL"
  ],
  "incompatible_patterns": [
    "SOL-MESSAGING-TRANSACTIONAL"
  ],
  "composition_notes": "Should not share implementation with transactional delivery without explicit separation.",
  "source_ids": [
    "RFC_8058",
    "RFC_5322",
    "OWASP_LOGGING_CHEATSHEET"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "RFC_8058",
    "RFC_5322",
    "OWASP_LOGGING_CHEATSHEET"
  ]
}
---

## Назначение

Send informational or marketing campaigns to a governed audience safely.

## Проблема

Bulk delivery needs consent management, stopping controls, duplicate suppression, and recovery paths.

## Когда применять

The message is sent to many recipients under a campaign lifecycle.

## Когда не применять

The message is a one-off event-driven transaction.

## Пользовательские сценарии

- confirm campaign basis
- select audience
- batch send
- pause or stop campaign
- review analytics

## Инварианты

- consent or lawful basis explicit
- suppression list wins over campaign audience
- duplicate suppression enabled
- stop command honored quickly

## Архитектурная схема

This pattern uses explicit components: campaign service, audience resolver, suppression list, batch sender, analytics tracker, audit logger.

## Данные и состояния

- draft
- scheduled
- running
- paused
- stopped
- completed
- failed

## Failure paths

- bounce spike
- complaint signal
- partial batch failure
- stop while running
- provider outage

## Security

- access control for campaign edits
- rate limit enforcement
- secure handling of recipient data

## Privacy

- respect unsubscribe choice
- minimize retention
- protect suppression list

## Наблюдаемость

- send rate
- bounce rate
- complaint rate
- suppression hits
- stop latency

## Accessibility

- accessible campaign controls
- readable recipient preview
- clear stop/pause actions

## Варианты реализации

- scheduled batch job
- queue-fed fanout
- segment-per-batch delivery

## Trade-offs

- batch size
- retry policy
- suppression retention
- campaign stop semantics

## Anti-patterns

- campaigns that cannot be paused
- mass mail with no suppression layer

## Декомпозиция задач

- design campaign lifecycle
- implement suppression checks
- add batching and retry
- test stop and complaint handling
- if unsubscribe is available, add one-click unsubscribe handling

## Проверки

- suppression respected
- stop command halts delivery
- duplicate recipients suppressed
- retry bounded
- unsubscribe signals validated if supported

## Evidence expectations

- campaign run log
- suppression evidence
- stop/complaint handling trace

## Связанные паттерны

- SOL-CROSS-RATE-LIMITING
- SOL-CROSS-IDEMPOTENCY
- SOL-CROSS-RETRY
- SOL-CROSS-AUDIT-LOGGING
- SOL-MESSAGING-TRANSACTIONAL
- transactional-only flow
- campaign without consent basis

## Источники

- RFC_8058
- RFC_5322
- OWASP_LOGGING_CHEATSHEET
