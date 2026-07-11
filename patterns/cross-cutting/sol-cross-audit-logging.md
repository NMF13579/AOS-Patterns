---
{
  "pattern_id": "SOL-CROSS-AUDIT-LOGGING",
  "title": "Audit Logging",
  "category": "cross-cutting",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Create a durable record of important events without exposing secrets or personal data unnecessarily.",
  "problem": "Security and compliance decisions depend on trustworthy logs that respect privacy and retention limits.",
  "applies_when": "An event matters for security, debugging, compliance, or lifecycle tracing.",
  "does_not_apply_when": "The event is purely local, ephemeral, and not useful for security or support.",
  "prerequisites": [
    "event taxonomy",
    "redaction policy",
    "retention policy",
    "sink availability"
  ],
  "required_user_flows": [
    "emit event",
    "persist event",
    "search event",
    "retain or purge per policy"
  ],
  "required_invariants": [
    "structured event fields",
    "no secret material in clear",
    "event correlation possible",
    "retention explicit"
  ],
  "required_components": [
    "event schema",
    "logger",
    "sink",
    "redaction filter",
    "retention manager"
  ],
  "required_state": [
    "accepted",
    "redacted",
    "retained",
    "purged",
    "failed to persist"
  ],
  "required_failure_paths": [
    "sink unavailable",
    "redaction failure",
    "write failure",
    "retention job failure"
  ],
  "required_security": [
    "tamper-aware storage where feasible",
    "access control to logs",
    "secret and token redaction"
  ],
  "required_privacy": [
    "minimize personal data",
    "purpose-bound retention",
    "redaction of sensitive identifiers"
  ],
  "required_observability": [
    "event volume",
    "write failures",
    "retention job results"
  ],
  "required_accessibility": [
    "searchable event wording",
    "clear timestamps and IDs"
  ],
  "implementation_variants": [
    "append-only log",
    "structured event sink",
    "outbox to observability pipeline"
  ],
  "required_decisions": [
    "event taxonomy",
    "retention period",
    "redaction level",
    "access policy"
  ],
  "safe_defaults": [
    "log significant actions",
    "redact secrets",
    "keep correlation ids"
  ],
  "forbidden_shortcuts": [
    "log passwords or raw tokens",
    "skip audit for privileged actions"
  ],
  "anti_patterns": [
    "unstructured logs with secrets",
    "audit event that cannot be correlated"
  ],
  "required_tasks": [
    "design event schema",
    "implement redaction",
    "wire sink",
    "validate retention and searchability"
  ],
  "conditional_tasks": [
    "if compliance needs exist, add retention review task"
  ],
  "ordering_constraints": [
    "redact before write",
    "persist before returning success for critical actions where needed"
  ],
  "split_conditions": [
    "split when domains need different retention or sinks"
  ],
  "merge_conditions": [
    "merge only when event schema and privacy policy match"
  ],
  "required_validation": [
    "sensitive data redacted",
    "critical event emitted",
    "retention policy works",
    "searchability preserved"
  ],
  "conditional_validation": [
    "tamper-aware features validated if used"
  ],
  "evidence_expectations": [
    "sample audit log",
    "redaction proof",
    "retention report"
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-IDENTITY-PASSWORD-AUTHENTICATION",
    "SOL-IDENTITY-PASSWORD-RECOVERY",
    "SOL-AUTHORIZATION-ROLE-BASED-ACCESS",
    "SOL-MESSAGING-TRANSACTIONAL",
    "SOL-MESSAGING-BULK"
  ],
  "incompatible_patterns": [
    "silent security changes",
    "logs with secrets by default"
  ],
  "composition_notes": "Required by nearly every other pattern as a non-authoritative trace of events.",
  "source_ids": [
    "OWASP_LOGGING_CHEATSHEET",
    "NIST_SP_800_63B"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z",
  "sources": [
    "OWASP_LOGGING_CHEATSHEET",
    "NIST_SP_800_63B"
  ]
}
---

## Назначение

Create a durable record of important events without exposing secrets or personal data unnecessarily.

## Проблема

Security and compliance decisions depend on trustworthy logs that respect privacy and retention limits.

## Когда применять

An event matters for security, debugging, compliance, or lifecycle tracing.

## Когда не применять

The event is purely local, ephemeral, and not useful for security or support.

## Пользовательские сценарии

- emit event
- persist event
- search event
- retain or purge per policy

## Инварианты

- structured event fields
- no secret material in clear
- event correlation possible
- retention explicit

## Архитектурная схема

This pattern uses explicit components: event schema, logger, sink, redaction filter, retention manager.

## Данные и состояния

- accepted
- redacted
- retained
- purged
- failed to persist

## Failure paths

- sink unavailable
- redaction failure
- write failure
- retention job failure

## Security

- tamper-aware storage where feasible
- access control to logs
- secret and token redaction

## Privacy

- minimize personal data
- purpose-bound retention
- redaction of sensitive identifiers

## Наблюдаемость

- event volume
- write failures
- retention job results

## Accessibility

- searchable event wording
- clear timestamps and IDs

## Варианты реализации

- append-only log
- structured event sink
- outbox to observability pipeline

## Trade-offs

- event taxonomy
- retention period
- redaction level
- access policy

## Anti-patterns

- unstructured logs with secrets
- audit event that cannot be correlated

## Декомпозиция задач

- design event schema
- implement redaction
- wire sink
- validate retention and searchability
- if compliance needs exist, add retention review task

## Проверки

- sensitive data redacted
- critical event emitted
- retention policy works
- searchability preserved
- tamper-aware features validated if used

## Evidence expectations

- sample audit log
- redaction proof
- retention report

## Связанные паттерны

- SOL-IDENTITY-PASSWORD-AUTHENTICATION
- SOL-IDENTITY-PASSWORD-RECOVERY
- SOL-AUTHORIZATION-ROLE-BASED-ACCESS
- SOL-MESSAGING-TRANSACTIONAL
- SOL-MESSAGING-BULK
- silent security changes
- logs with secrets by default

## Источники

- OWASP_LOGGING_CHEATSHEET
- NIST_SP_800_63B
