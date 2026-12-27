# Library Evolution Algorithm

This document defines the **agent-safe algorithm** for adding a new section, pattern family, or advisory engine to `AOS-Patterns`.

Primary boundary contract: `REPOSITORY_SCOPE_AND_CONTENT_POLICY.md` (`AOS-SP-REPOSITORY-SCOPE`).

## Why this algorithm exists

Without a fixed workflow, the repository tends to drift in four ways:
- different naming and granularity across sections;
- duplicated concepts expressed in multiple incompatible forms;
- weak validator coverage;
- accidental expansion into `AOS-MD` governance responsibilities.

The purpose of the algorithm is to keep the library:
- advisory-only;
- deterministic;
- provenance-backed;
- machine-checkable;
- internally consistent across sections.

## Core rule

**AOS-MD guides the process; the consuming project owns requirements and decisions.**

**AOS-Patterns recommends.**

If a proposed addition needs approval, execution authority, lifecycle control, Risk Profile assignment, task routing, project mutation, or project-owned Source of Truth, it does not belong here.

## Agent algorithm for adding a new section

### Stage 0 — Admission check

Before creating files, the agent must answer all of these questions with `yes`:

1. Is this addition still advisory knowledge rather than control logic?
2. Can the inputs be structured?
3. Can the outputs be structured and deterministic?
4. Can a validator check the boundary and fixture contracts?
5. Do project decisions and Source of Truth remain in the consuming project under its AOS-MD workflow?

If any answer is `no`, stop and escalate to human review.

### Stage 1 — Boundary first

Before writing implementation code:
- update `REPOSITORY_SCOPE_AND_CONTENT_POLICY.md` if the new section introduces a new knowledge area;
- state what the new section **may** do;
- state what it **must not** do;
- name who owns decisions outside the section;
- state which authority fields must remain `false`.

No new section should begin with code before its boundary is written down.

### Stage 2 — Request/report contract first

If the new section is executable or reviewable, define first:
- request schema;
- report schema;
- status values;
- exit codes;
- authority contract;
- deterministic ordering expectations.

This prevents the content layer from growing before the machine contract exists.

### Stage 3 — Registry contract first

Before adding individual entries, define the registry shape for the new section:
- stable IDs;
- required metadata;
- category and domain fields;
- applicability fields;
- relation/dependency fields;
- provenance fields;
- importance classes such as `required`, `conditional`, `recommended`, `optional`, or `possible_conflict`.

### Stage 4 — Minimum seed set

A new section is incomplete unless it includes at least:
- registry entrypoint or index;
- overview document;
- authoring guide;
- positive example;
- negative example;
- validator checks;
- tests;
- CLI/loader only if the section is executable.

This rule prevents empty placeholder sections.

### Stage 5 — TDD and fixtures before full implementation

For deterministic logic, the agent must work in this order:
1. failing tests;
2. positive fixtures;
3. negative fixtures;
4. minimal implementation;
5. deterministic replay validation.

A negative fixture passes only when the section rejects it in the **expected structured way**.

### Stage 6 — Cross-section consistency check

Before accepting the section, compare it against existing repository knowledge:
- does it reuse repository terminology?
- does it duplicate an existing section?
- does it introduce a second way to model the same idea?
- does it conflict with existing IDs or categories?
- does it blur the line between advisory knowledge and governance?

If any answer is `yes`, normalize before merge.

### Stage 7 — Validator integration is mandatory

Every new section must add explicit validator coverage for the parts that matter. Minimum expectations:
- required files present;
- schemas parse;
- registry integrity;
- duplicate IDs blocked;
- provenance presence;
- forbidden authority claims blocked;
- fixture contracts enforced;
- deterministic replay checked when applicable.

If a rule matters socially but is not encoded technically, assume it will drift.

### Stage 8 — Dogfood replay before review

Before the section is considered review-ready:
- run positive scenarios at least twice;
- compare canonical JSON or normalized outputs byte-for-byte when applicable;
- run negative scenarios;
- confirm structured refusals;
- confirm `PASS` does not imply approval.

### Stage 9 — Human review boundary

The agent may prepare the section, but must not imply that:
- the section is approved for project use;
- the project must follow the section automatically;
- the addition authorizes execution or release.

Human review still decides acceptance.

## Agent checklist for adding a new section

- [ ] admission check passed
- [ ] repository boundary updated if needed
- [ ] request/report contract defined
- [ ] registry/index contract defined
- [ ] overview doc added
- [ ] authoring guide added or updated
- [ ] positive fixture added
- [ ] negative fixture added
- [ ] validator checks added
- [ ] tests added
- [ ] deterministic replay validated
- [ ] no authority drift introduced

## Agent checklist for adding a new pattern family inside an existing section

Use a lighter path when no new section is introduced:
- [ ] stable IDs defined
- [ ] category/domain consistent with existing section
- [ ] no duplicate semantics with an existing family
- [ ] provenance present
- [ ] fixtures updated
- [ ] validator still passes
- [ ] docs still describe the family accurately

## What the agent must never do

When adding sections, the agent must never:
- smuggle routing logic into the library;
- attach approval meaning to validator PASS;
- create a second canonical boundary document;
- add free-text authority claims to examples or reports;
- skip negative fixtures;
- rely on hidden heuristics instead of structured contracts.


## Section manifest template

Use `templates/new-section-manifest.template.yaml` when starting a new section.
Store the filled result in `section-manifests/<section-id>.yaml`.

The agent should copy the template, fill it in before implementation, and use it as the working checklist during the section rollout.

Recommended usage:
1. copy the template into a temporary planning artifact or draft manifest for the proposed section;
2. fill `admission_check`, `boundary_update`, `contracts`, and `registry_contract` before writing code;
3. use `minimum_seed_set`, `implementation_order`, and `validation_plan` as the execution checklist;
4. do not claim the section is ready until `completion_checklist` is satisfied.


Example filled manifest:
- `section-manifests/obs-quality-gates.example.yaml`
