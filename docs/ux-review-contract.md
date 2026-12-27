# UX Review Contract

## Request

Required fields:
- `request_id`
- `schema_version`
- `selected_solution_patterns`
- `actors`
- `journeys`
- `pages`

Forbidden request content:
- approval fields
- risk profile
- lifecycle
- execution authority
- secrets
- environment variables

## Report

The report is deterministic and advisory-only.

Key status values:
- `REVIEW_COMPLETE`
- `REVIEW_COMPLETE_WITH_SUGGESTIONS`
- `INVALID_REQUEST`
- `INVALID_UX_LIBRARY`
- `UNSUPPORTED_SCHEMA`
- `UNKNOWN_BLOCKED`

`decision_required: true` means a human must decide in the consuming project. It is not an automatic acceptance or rejection.

## Canonical suggestion typing

The engine should minimize duplicate advisory noise.

Canonical rule:
- `missing_state` = the page lacks a required visible/system state representation;
- `missing_failure_path` = a distinct failure/recovery branch is absent and is **not already represented** as the same missing state on the same page.

Therefore the same `(page_id, state_id)` pair must not appear both as `missing_state` and `missing_failure_path` in one report.

The engine may still report the same `state_id` on different pages if each page independently lacks that state.

## Snapshot identity and coverage limits (0.4.0 candidate)

`library_version` is required and must exactly equal the UX and SOL registry and library versions in the same snapshot root.
The SOL registry and cards are validated by the SOL loader; UX registry/card identities must agree. Registry, metadata and card paths reject symlink components within the snapshot. Reports use the verified registry version; incompatible or missing versions are invalid.
Unknown SOL IDs are invalid requests. Known SOL IDs without a UX link return
`UNKNOWN_BLOCKED` with explicit `unknowns` and any linked suggestions; this means
UX coverage is unavailable for those patterns, not that project execution is blocked.
A complete report covers only machine-checked skeleton structure, not accessibility,
visual design or acceptance. Accessibility obligations remain advisory reference cards
for manual/project-specific verification. `excluded_recommendations` is informational;
it does not suppress required checks or grant authority.
