---
{
  "blueprint_id": "SOL-DEVOPS-ENVIRONMENT-PROFILE-AGENT-BLUEPRINT",
  "pattern_id": "SOL-DEVOPS-ENVIRONMENT-PROFILE-AGENT",
  "title": "DevOps Environment Profile Agent Task Blueprint",
  "version": "0.1.0",
  "status": "DRAFT",
  "last_reviewed": "2026-07-14T12:58:47Z"
}
---

# Task Blueprint for SOL-DEVOPS-ENVIRONMENT-PROFILE-AGENT

## Template tasks

| task kind | purpose |
|---|---|
| research | identify the provider, host, and service boundary |
| architecture | define how the local environment profile is structured |
| implementation | build capture, normalization, and refresh behavior |
| integration | wire the pattern into the DevOps knowledge pack and registry |
| migration | move from ad hoc notes to structured profiles safely |
| security | verify source discipline, redaction, and profile safety |
| positive validation | prove profile creation and reuse work |
| negative validation | prove ambiguous or unsafe cases fail closed |
| dogfood | use the pattern on a realistic provider or service scenario |
| reconciliation | compare docs, registry, and blueprint for consistency |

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

- Do not grant execution authority to the blueprint.
- Do not let raw capture become canonical truth.
- Keep the profile local, structured, and refreshable.
- Use official documentation only for the initial capture.
- Verify read-only or dry-run behavior before risky actions.
