# AGENTS

Primary boundary contract: `REPOSITORY_SCOPE_AND_CONTENT_POLICY.md` (`AOS-SP-REPOSITORY-SCOPE`). If a proposed change touches agent control, project control, lifecycle, approval, Risk Profile, or execution authority, treat it as out of scope for this repository and escalate to human review.

Section-addition workflow: `docs/library-evolution-algorithm.md`. When adding a new section, pattern family, advisory engine, schema family, or authoring contract, follow that algorithm instead of improvising a local workflow.
Use `templates/new-section-manifest.template.yaml` as the checklist/template before implementation begins, then store the filled result under `section-manifests/`.

## Operating mode

- Default to read-only unless a task explicitly requires writes in this repository.
- Do not expand scope beyond the approved repository goal.
- Do not modify the consuming project or AOS-MD from this repository; coordinated consumer updates need their own scope.
- Do not simulate approval, risk assignment, or human sign-off.
- When something cannot be established, say `UNKNOWN` or `UNKNOWN_BLOCKED`.

## Provenance

- Every security-critical recommendation must trace to `provenance/sources.yaml`.
- Do not invent authority claims.
- Do not copy large external fragments into patterns.

## Validation

- Use `validators/validate_library.py` before committing changes.
- Use the JSON mode when the result needs machine parsing.
- Do not repair patterns automatically from validation output without a human-visible review.

## Patterns

- Every pattern must have stable `pattern_id` and must not be reused after deletion.
- Every pattern must be registered in `registry.yaml`.
- Every registry entry must resolve to an existing file.
- All pattern files must include YAML frontmatter and the required section headings.

## Fixtures

- Positive fixtures must validate the intended shape.
- Negative fixtures must fail for the expected reason.
- Do not turn fixtures into hidden production logic.

## Git workflow

- Use `dev` for ongoing library work.
- Do not merge `dev` into `main` unless a separate human checkpoint authorizes it.
- Do not create releases or tags here.
- Do not push anything outside this repository.

## Temporary workspace

- Use `.aos-tmp/` for scratch work only.
- `.aos-tmp/` is disposable, local-only, and not source of truth.
- Do not store evidence or final documentation there.

## Deterministic selection engine

- `pattern_selection/` contains the deterministic Pattern Selection and Composition Engine.
- It accepts structured requests only; free text is out of scope.
- Use `pattern_selection.cli` for local dogfood runs; do not name a local package `selectors`.
- Selection reports are not approval, risk assignment, or execution authorization.

## Integration templates

- `integration-templates/` defines non-authoritative consumption contracts for future AOS-MD integration.
- Do not treat integration templates as Solution Patterns or approval artifacts.
- Do not let a selection report or router handoff imply execution authority.

## UX review library

- `ux_knowledge/` is advisory-only and deterministic.
- UX review reports are not project decisions.
- `authority.*` fields must always remain `false`.
- Keep UX knowledge framework-neutral; do not generate components or final visual style here.
