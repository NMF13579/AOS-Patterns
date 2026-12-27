# Pattern Authoring Guide

A pattern is a durable engineering shape. It should explain:

- the problem it solves
- when it applies and when it does not
- mandatory user flows
- required invariants and failure paths
- required security and privacy rules
- decisions that stay with a human
- safe defaults and forbidden shortcuts
- what evidence proves the pattern was used correctly

## Writing rules

- keep the pattern implementation-neutral
- do not write copy-paste code
- do not claim production readiness for DRAFT patterns
- do not imply approval
- cite provenance for security-sensitive guidance

## Required body sections

Each file must include all required section headings in the documented order.

## When adding a new pattern family

If the change introduces a **new family** rather than a single new pattern, follow `docs/library-evolution-algorithm.md` first.

Minimum expectations for a new family:
- stable ID namespace;
- clear distinction from existing families;
- registry support;
- positive and negative fixtures;
- validator coverage;
- documentation update.


Use `templates/new-section-manifest.template.yaml` when the change grows from a single pattern into a new section or pattern family.
