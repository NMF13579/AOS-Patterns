# AGENTS

## Operating mode

- Default to read-only unless a task explicitly requires writes in this repository.
- Do not expand scope beyond the approved repository goal.
- Do not modify AOS-FARM from this repository.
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
