> Historical AOS-FARM examples are retained for reference and reproducibility. AOS-MD consumption uses its pinned retrieval contract; these examples do not grant any authority or establish current governance.

# Integration Templates

These templates define the **consumption boundary** between the deterministic Pattern Selection Engine and a future AOS-FARM adapter.

They are not Solution Patterns. They do not authorize execution, approval, Risk Profile assignment, commit, push, merge, or release.

## Flow

```text
Specification
→ structured selection request
→ deterministic selection report
→ decision ledger
→ draft task breakdown
→ controlled task brief
→ explicit human execution authorization
→ router handoff
```

## Rules

- All references must stay relative and root-bounded.
- Library identity must be pinned by revision and digest.
- `DRAFT` patterns are advisory for planning only.
- Router handoff cannot grant authority.
- Update impact must trigger explicit reselection and human review.
