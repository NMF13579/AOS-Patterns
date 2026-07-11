---
{
  "example_id": "EXAMPLE-SOL-MESSAGING-TRANSACTIONAL",
  "title": "Payment Confirmation Email",
  "status": "DRAFT",
  "selected_patterns": [
    "SOL-MESSAGING-TRANSACTIONAL",
    "SOL-CROSS-IDEMPOTENCY",
    "SOL-CROSS-RETRY",
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "last_reviewed": "2026-07-11T06:21:40Z"
}
---

# Payment Confirmation Email

## Input

A realistic product requirement for payment confirmation email.

## Selected patterns

- SOL-MESSAGING-TRANSACTIONAL
- SOL-CROSS-IDEMPOTENCY
- SOL-CROSS-RETRY
- SOL-CROSS-AUDIT-LOGGING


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

