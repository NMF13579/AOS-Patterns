# AOS-Solution-Patterns

Repository of Solution Patterns, registry metadata, composition rules, schemas, fixtures, and deterministic selection tooling.

## What is here

- pattern files under `patterns/`
- registry index in `registry.yaml`
- schemas in `schemas/`
- deterministic selector in `pattern_selection/`
- validation tooling in `validators/`
- docs in `docs/`

## Deterministic Pattern Selection Engine

The repository now includes a **Pattern Selection and Composition Engine**. It answers:

> Which Solution Patterns are required for a structured Specification, and can the resulting set be safely composed?

It does **not**:
- act as an agent router;
- perform LLM reasoning;
- assign approval or risk profiles;
- authorize execution, merge, push, or release.

### CLI

```bash
python3 -m pattern_selection.cli select   --request examples/selection/password-recovery-request.yaml   --registry registry.yaml   --json
```

### Status

Selection statuses are local engine states only:
- `SELECTION_COMPLETE`
- `SELECTION_COMPLETE_WITH_DECISIONS`
- `NO_MATCH`
- `MISSING_PREREQUISITE`
- `PATTERN_CONFLICT`
- `DEPENDENCY_CYCLE`
- `INVALID_REQUEST`
- `INVALID_REGISTRY`
- `UNSUPPORTED_SCHEMA`
- `HUMAN_REVIEW_REQUIRED`
- `UNKNOWN_BLOCKED`


### Validation

```bash
python3 validators/validate_library.py
python3 validators/validate_library.py --json
python3 -m unittest discover -s tests -v
```

`fixtures/selection/negative/` uses explicit expected-refusal contracts. A negative fixture passes only when the Engine rejects it with its declared status and exit code; this validation PASS is not approval.

## Integration templates

`integration-templates/` contains the contract pack for future AOS-FARM consumption: snapshot identity, request provenance, selection consumption, decision ledger, draft task-breakdown mapping, constrained router handoff, and update impact. These templates are non-authoritative and do not implement routing or governance.


## Repository scope policy

The normative boundary document is `docs/repository-scope-and-content-policy.md` (`AOS-SP-REPOSITORY-SCOPE`). It defines what this repository may contain, what it must not contain, and why `AOS-Solution-Patterns` remains advisory-only and optional relative to `AOS-FARM`.
