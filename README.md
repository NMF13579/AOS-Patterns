# AOS Solution Patterns

AOS Solution Patterns is a **versioned advisory library** of product and engineering patterns that AOS-FARM can consume when it turns an approved Specification into architecture, tasks, validation obligations, and expected evidence.

## What this is

- a reusable library of pattern schemata, not production code
- a source of architectural guidance, not project authority
- a versioned registry with provenance and validation rules

## What it is not

- not the source of truth for a user project
- not approval
- not risk assignment
- not execution authority
- not a license decision
- not a release

## How an agent uses it

1. read the Specification
2. extract required capabilities
3. select matching patterns
4. include mandatory cross-cutting patterns
5. check prerequisites and incompatibilities
6. compose an architecture proposal
7. derive a task graph
8. derive validation obligations and evidence expectations
9. check coverage against acceptance criteria

## Pattern vs code

A pattern describes a proven engineering shape:
- when it applies
- when it does not apply
- what decisions a human must make
- what failure paths must exist
- what security and privacy rules are mandatory
- what evidence must exist

It does **not** ship ready-made application code.

## Provenance

Every security-critical rule must point to sources in `provenance/sources.yaml`. The library follows a neutral extraction process:

source principle -> normalization -> applicability check -> own wording -> provenance

## Verification

Run:

```bash
python3 validators/validate_library.py
python3 validators/validate_library.py --json
python3 -m unittest discover
```

## Proposal workflow

To propose a new pattern, add:
- a pattern file with frontmatter
- a registry entry
- provenance references
- a task blueprint
- tests and fixtures if the pattern changes validation behavior

## Why main is not read directly

AOS-FARM should consume a pinned revision and a local snapshot. The moving `main` branch is not the authoritative contract for consumption.

## Approval and update rules

- PASS is not approval
- Evidence is not approval
- UNKNOWN is not OK
- NOT_RUN is not PASS
- updates must be explicit
