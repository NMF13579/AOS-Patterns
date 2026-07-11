# Architecture

The repository is organized as a small knowledge system:

- `library.yaml` describes the library-level contract
- `registry.yaml` maps stable pattern IDs to files
- `patterns/` contains the pattern narratives and frontmatter
- `task-blueprints/` contains task decomposition templates
- `provenance/sources.yaml` records source grounding
- `schemas/` define the expected shapes
- `fixtures/` hold good and bad cases for validation
- `validators/validate_library.py` enforces the local contract
- `docs/repository-scope-and-content-policy.md` (`AOS-SP-REPOSITORY-SCOPE`) defines the repository boundary that the validator and reviewers enforce

## Design choices

- advisory-only, not executable authority
- pinned revision and local snapshot are required for consumption
- no automatic update path
- no read-from-moving-main contract
- all security-critical rules carry provenance

## Composition model

The agent follows:

Specification -> capabilities -> candidates -> prerequisites -> composition -> task graph -> validation obligations -> evidence -> coverage

Unknown or conflicting decisions remain `UNKNOWN_BLOCKED` until a human resolves them.
