# AOS-Patterns

Repository of Solution Patterns, registry metadata, composition rules, schemas, fixtures, and deterministic selection tooling.

## What is here

- pattern files under `patterns/`
- registry index in `registry.yaml`
- schemas in `schemas/`
- deterministic selector in `pattern_selection/`
- validation tooling in `validators/`
- docs in `docs/`
- FPF reference pack in `docs/fpf/`
- DevOps reference pack in `docs/devops/`

## Candidate identity

The combined library candidate is version `0.5.0`, schema `1`, status `DRAFT`. Existing pattern IDs are retained. The isolated 0.5.0 DRAFT adds one advisory Post-Release Hygiene engineering card; v0.4.0 published snapshots remain unchanged. The registry tracks individual card versions, including Idempotency, Retry, Tenant Isolation, Offline Sync and Transactional Messaging at `0.1.1`. Four UI/UX cards have candidate revision `0.2.0` following [the bounded UI/UX pilot](docs/ui-ux-testing-pilot-2026-12-28.md); the library identity and schema are unchanged. The candidate is not a release or installation.

The stable machine ID remains `AOS-SOLUTION-PATTERNS`; 21 original cards are retained, 22 additive DRAFT cards cover architecture, API, data, testing, CI, reliability, security and UI/UX. The 92 UX skeleton entries are unchanged. Display name and repository location may change independently from the digest-bound pin. See [engineering principles and pilot](docs/engineering-principles-and-pilot.md).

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

Invocation rule:
- library CLIs should be launched as modules, for example `python3 -m pattern_selection.cli ...` and `python3 -m ux_knowledge.cli ...`;
- `validators/validate_library.py` is the supported direct-entry script and bootstraps the repo root explicitly.

`fixtures/selection/negative/` uses explicit expected-refusal contracts. A negative fixture passes only when the Engine rejects it with its declared status and exit code; this validation PASS is not approval.

## Integration templates

`integration-templates/` contains the contract pack for historical structured integration examples (not an AOS-MD runtime contract): snapshot identity, request provenance, selection consumption, decision ledger, draft task-breakdown mapping, constrained router handoff, and update impact. These templates are non-authoritative and do not implement routing or governance.


## Repository scope policy

The normative boundary document is `REPOSITORY_SCOPE_AND_CONTENT_POLICY.md` (`AOS-SP-REPOSITORY-SCOPE`). It defines what this repository may contain, what it must not contain, and why `AOS-Patterns` remains advisory-only and optional relative to `AOS-MD`.


## UX Completeness and Recommendation Library

The repository now includes a deterministic, advisory-only UX Completeness and Recommendation Library. It reviews a structured Project UX Skeleton and returns byte-stable suggestions about missing pages, flows, elements, states, and failure paths. Accessibility obligations remain reference knowledge for project-specific review, not automatic checks. It does **not** mutate the project, grant approval, assign risk, or choose the final design.

```bash
python3 -m ux_knowledge.cli review \
  --request examples/ux-review/password-recovery-incomplete.yaml \
  --ux-registry ux-patterns/registry.yaml \
  --solution-registry registry.yaml \
  --json
```


## Library evolution algorithm

When an agent adds a new section, pattern family, schema family, or advisory engine, it must follow `docs/library-evolution-algorithm.md`.

Short form:
- boundary first;
- request/report contract first;
- registry contract first;
- fixtures/tests before full implementation;
- validator integration is mandatory;
- deterministic replay before review.

Starter template: `templates/new-section-manifest.template.yaml`
Manifest records: `section-manifests/<section-id>.yaml`

Example filled manifest: `section-manifests/obs-quality-gates.example.yaml`
