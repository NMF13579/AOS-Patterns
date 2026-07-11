---
{
  "blueprint_id": "SOL-IDENTITY-PASSWORD-AUTHENTICATION-BLUEPRINT",
  "pattern_id": "SOL-IDENTITY-PASSWORD-AUTHENTICATION",
  "title": "Password Authentication Task Blueprint",
  "version": "0.1.0",
  "status": "DRAFT",
  "last_reviewed": "2026-07-11T06:21:40Z"
}
---

# Task Blueprint for SOL-IDENTITY-PASSWORD-AUTHENTICATION

## Template tasks

| task kind | purpose |
|---|---|
| research | resolve technical uncertainty |
| architecture | define the shape before implementation |
| implementation | build the pattern mechanics |
| integration | wire the pattern into the app |
| migration | move from old behavior safely |
| security | verify threat-sensitive details |
| positive validation | prove the happy path works |
| negative validation | prove bad inputs fail closed |
| dogfood | use the pattern on a realistic scenario |
| reconciliation | compare Specification, tasks, and evidence |

## Required fields for each task

- `task_id`
- `parent_id`
- `origin`
- `implements`
- `depends_on`
- `scope`
- `primary_outcome`
- `definition_of_done`
- `validation`
- `expected_evidence`
- `human_checkpoint`

## Notes

- Do not add approval or execution authority to tasks.
- Do not expand scope beyond the approved Specification.
- Use the blueprint to generate tasks, not to auto-execute them.

