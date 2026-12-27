# UX Pattern Authoring Guide

Each UX pattern must include:

- stable `ux_pattern_id`
- category and domain
- normalized advisory summary
- explicit applicability
- links to existing Solution Pattern IDs when relevant
- required / conditional / recommended / optional separation
- customizable properties
- protected invariants
- provenance sources

Do not copy full external design-system text. Record normalized guidance and provenance instead.

## When adding a new UX pattern family or UX section

Follow `docs/library-evolution-algorithm.md` before implementation.

Additional UX-specific rules:
- keep the family framework-neutral;
- do not generate components or visual style systems here;
- keep `Project UX Skeleton` ownership in `AOS-FARM`;
- ensure the report remains advisory-only and deterministic;
- do not let one `(page_id, state_id)` become duplicate advisory noise across incompatible suggestion types.


For a new UX section or UX pattern family, start from `templates/new-section-manifest.template.yaml` and fill the boundary/contract fields before adding files.
