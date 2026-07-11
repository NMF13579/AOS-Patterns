---
{
  "example_id": "EXAMPLE-SOL-IDENTITY-PASSWORD-RECOVERY",
  "title": "Password Recovery",
  "status": "DRAFT",
  "selected_patterns": [
    "SOL-IDENTITY-PASSWORD-RECOVERY",
    "SOL-MESSAGING-TRANSACTIONAL",
    "SOL-CROSS-RATE-LIMITING",
    "SOL-CROSS-AUDIT-LOGGING",
    "SOL-CROSS-IDEMPOTENCY",
    "SOL-CROSS-RETRY",
    "SOL-IDENTITY-SESSION-MANAGEMENT"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z"
}
---

# Password Recovery

## Input

A realistic product requirement for password recovery.

## Selected patterns

- SOL-IDENTITY-PASSWORD-RECOVERY
- SOL-MESSAGING-TRANSACTIONAL
- SOL-CROSS-RATE-LIMITING
- SOL-CROSS-AUDIT-LOGGING
- SOL-CROSS-IDEMPOTENCY
- SOL-CROSS-RETRY
- SOL-IDENTITY-SESSION-MANAGEMENT


## Required human decisions

- choose the session revocation policy
- choose the notification or delivery policy
- confirm privacy and retention defaults
- confirm any unresolved scope boundaries

## Task graph

- research uncertain areas
- define architecture
- implement the pattern mechanics
- integrate with surrounding flows
- run positive validation
- run negative validation
- reconcile coverage against acceptance criteria

## Negative paths

- unknown or expired token
- duplicate delivery attempt
- rate limit exceeded
- missing consent or missing basis (for bulk messaging)

## Validation

- verify selected patterns cover the acceptance criteria
- verify forbidden shortcuts are absent
- verify evidence is produced for the failure paths

## Coverage

- acceptance criteria mapped to tasks
- validation tasks mapped to each required failure path
- unresolved decisions recorded instead of hidden

## Human checkpoints

- approve the open decisions
- approve any scope boundary that remains unresolved
- approve whether the pattern is actually suitable

