# AOS-FARM Integration Contract

This is a future contract for connecting AOS-FARM to a pinned revision of this library.

## Required conditions

- select a specific library version and revision
- record a manifest and digest
- use a local read-only snapshot
- do not read the moving `main` branch directly
- do not allow hidden updates
- re-validate after any explicit update
- record the selected pattern IDs and versions in the consuming project
- keep the consuming project's Specification as source of truth
- keep the consuming project's task graph as source of truth for decomposition
- keep the consuming project's evidence as proof of execution
- fail closed on unknown or corrupted snapshots

## Authority boundary

The external library does not grant execution authority, approval, or risk assignment.

## Update rule

Updates must be explicit, reviewed, and re-validated.
