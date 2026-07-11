# Selection Rules

Selection is not keyword matching alone.

## Process

1. read the approved Specification
2. extract required capabilities
3. search registry candidates by capability and constraints
4. check prerequisites
5. select the primary pattern
6. add mandatory cross-cutting patterns
7. check incompatibilities and composition notes
8. surface unresolved human decisions
9. derive the task graph
10. validate coverage against acceptance criteria

## Selection record

Every choice should record:

- `selected_pattern_id`
- `selected_pattern_version`
- `selection_reason`
- `matched_requirements`
- `matched_acceptance_criteria`
- `unresolved_decisions`
- `rejected_candidates`

## Failure handling

- unknown prerequisite -> `UNKNOWN_BLOCKED`
- conflicting patterns -> `BLOCKED`
- missing source grounding for a security rule -> `BLOCKED`
