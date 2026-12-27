# Integration Contract (historical filename)

AOS-MD uses its own pinned, read-only retrieval tool; the historical AOS-FARM templates below are optional reference examples, not mandatory AOS-MD workflow. Preserve them for reproducibility. The consuming project owns all decisions and execution permissions.

This library is consumed as a **pinned, read-only snapshot**. It remains advisory for deterministic selection and composition only. The boundary contract is `REPOSITORY_SCOPE_AND_CONTENT_POLICY.md` (`AOS-SP-REPOSITORY-SCOPE`).

## Required conditions

- pin a specific library revision and digest;
- record a snapshot manifest;
- use a local read-only snapshot;
- do not read moving `main` or `dev` directly;
- re-run validation after every explicit update;
- keep the consuming project Specification as source of truth;
- keep the consuming project task graph as source of truth for decomposition;
- keep execution evidence in the consuming project, not in this library;
- fail closed on unknown, corrupted, or drifting snapshots.

## Artifact pack

- `integration-templates/library-snapshot-manifest.*`
- `integration-templates/selection-request-provenance.*`
- `integration-templates/selection-consumption-record.*`
- `integration-templates/selection-decision-ledger.*`
- `integration-templates/selection-to-task-breakdown.*`
- `integration-templates/selection-router-handoff.*`
- `integration-templates/library-update-impact.*`

## One-way flow

```text
Specification
→ structured selection request
→ deterministic selection report
→ decision ledger
→ draft task breakdown
→ Controlled Task Brief
→ explicit human execution authorization
→ Router Agent
→ Executor Agent
```

## Authority boundary

The external library does not grant execution authority, approval, Risk Profile assignment, commit, push, merge, or release authority.

## Router boundary

The Router Agent may choose an executor only after a separately authorized Controlled Task Brief exists. Router handoff must not change selected patterns, scope, decisions, or authority.

## Update rule

Explicit update → validate snapshot → calculate impact → re-run selection → human review.
