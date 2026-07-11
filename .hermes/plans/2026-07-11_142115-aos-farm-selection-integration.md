# AOS-FARM Pattern Selection Integration Implementation Plan

> **For Hermes:** Execute this plan only after explicit human authorization. Keep `AOS-FARM` unchanged during Phase 1. Do not commit, push, merge, release, assign a Risk Profile, or simulate approval.

**Goal:** Add the minimum contract and template pack needed to consume deterministic Pattern Selection reports safely from AOS-FARM without turning selection into agent routing, lifecycle authority, or automatic execution.

**Architecture:** `AOS-Solution-Patterns` remains a pinned, read-only selection library. It will publish integration contracts and templates for request provenance, library snapshot identity, result consumption, unresolved decisions, planning handoff, and constrained router handoff. A future adapter in `AOS-FARM` consumes these artifacts only after a separate human checkpoint; it owns governance, task briefs, and execution authorization.

**Tech Stack:** Markdown, JSON Schema, JSON/YAML-compatible repository files, Python 3.11 standard library, current `pattern_selection` CLI, `validators/validate_library.py`, `unittest`.

---

## Scope and non-goals

### In scope — Phase 1, this repository only

- `NMF13579/AOS-Solution-Patterns`
- New integration templates and their schemas/fixtures/tests.
- Small, backwards-compatible extensions to Selection Request/Report contracts where provenance or maturity visibility is missing.
- Validator support for the new templates and expected negative cases.
- Documentation that keeps Engine selection separate from model/agent routing and human authority.

### Explicitly out of scope

- Any edit to `NMF13579/AOS-FARM`.
- A runtime adapter, LLM capability extraction, model routing, agent routing, RAG, embeddings, network loading, auto-update, or web service.
- Automatic task execution, approval, Risk Profile assignment, commit, push, merge, release, or production claim.

### Key safety rule

```text
SELECTION_COMPLETE
≠ READY_FOR_EXECUTION
≠ human approval
≠ execution authorization
≠ authority to route an executor
```

---

## Current facts to preserve

- The library contains 12 patterns: identity, authorization, messaging, and cross-cutting concerns.
- Every current registry pattern has `maturity: DRAFT`.
- `pattern_selection` is deterministic and accepts structured requests only.
- Existing AOS-FARM materials already contain Controlled Task Brief, unknown-resolution, execution authorization, executor handoff, evidence, commit, and push templates. Do not duplicate those governance artifacts in this repository.
- The library already has `docs/aos-farm-integration-contract.md`, but it does not yet provide a complete machine-readable artifact pack for consumption.

---

# Phase 0 — Preflight and contract review

### Task 1: Reconstruct the current baseline

**Objective:** Verify the exact library state before any editing.

**Files:**
- Read: `AGENTS.md`
- Read: `registry.yaml`
- Read: `schemas/selection-request.schema.json`
- Read: `schemas/selection-report.schema.json`
- Read: `docs/aos-farm-integration-contract.md`
- Read: `docs/selection-engine.md`
- Read: `validators/validate_library.py`

**Step 1: Verify branch and baseline**

Run:

```bash
git fetch origin
git status --short --untracked-files=all
git branch --show-current
git rev-parse HEAD
git rev-parse origin/dev
git rev-list --left-right --count HEAD...origin/dev
git diff --check
```

**Expected:** No divergence; no unfinished merge/rebase/cherry-pick; any pre-existing untracked files are inventoried and untouched.

**Step 2: Run baseline validation**

```bash
python3 validators/validate_library.py
python3 validators/validate_library.py --json
python3 -m unittest discover -s tests -v
python3 -m pattern_selection.cli --help
```

**Expected:** Existing validation remains PASS before new work begins.

**Stop condition:** If tracked worktree contains unrelated changes, stop with `BLOCKED`; do not discard or modify them.

---

# Phase 1 — Library-only integration contract pack

## Artifact layout

Create a dedicated integration area. It must not pretend to be an application Solution Pattern category.

```text
integration-templates/
├── README.md
├── library-snapshot-manifest.schema.json
├── library-snapshot-manifest.example.yaml
├── selection-request-provenance.schema.json
├── selection-request-provenance.example.yaml
├── selection-consumption-record.schema.json
├── selection-consumption-record.example.yaml
├── selection-decision-ledger.schema.json
├── selection-decision-ledger.example.yaml
├── selection-to-task-breakdown.schema.json
├── selection-to-task-breakdown.example.yaml
├── selection-router-handoff.schema.json
├── selection-router-handoff.example.yaml
├── library-update-impact.schema.json
└── library-update-impact.example.yaml
```

Use JSON syntax for schema files. Examples may use existing repository JSON/YAML-compatible conventions. Do not add a YAML dependency merely for examples.

### Task 2: Add a library snapshot manifest contract

**Objective:** Make the exact consumed library revision reproducible and detectable after updates.

**Files:**
- Create: `integration-templates/library-snapshot-manifest.schema.json`
- Create: `integration-templates/library-snapshot-manifest.example.yaml`
- Modify: `docs/aos-farm-integration-contract.md`
- Test: `tests/test_integration_templates.py`

**Step 1: Write failing tests**

Test a valid manifest contains:

```json
{
  "schema_version": 1,
  "library_id": "AOS-SOLUTION-PATTERNS",
  "library_version": "0.1.0",
  "registry_version": "0.1.0",
  "pinned_revision": "<40-hex-git-sha>",
  "snapshot_digest": "sha256:<64-hex>",
  "retrieval_mode": "local_read_only_snapshot",
  "hidden_updates_allowed": false,
  "validator_status": "NOT_RUN"
}
```

Add negative cases for missing digest, a moving branch reference, an absolute local path, `hidden_updates_allowed: true`, and a claimed `validator_status: PASS` without executed validation metadata.

**Step 2: Run the new tests and confirm failure**

```bash
python3 -m unittest discover -s tests -p 'test_integration_templates.py' -v
```

Expected: FAIL because the contract does not exist.

**Step 3: Create the schema and example**

Rules:
- `additionalProperties: false` unless an explicit `metadata` object is necessary.
- Require revision and digest; branch name alone is insufficient.
- Forbid `main`, `dev`, `HEAD`, floating tags, and remote URLs as the resolved identity.
- Require `retrieval_mode: local_read_only_snapshot`.
- Preserve `NOT_RUN` as distinct from `PASS`.
- The manifest contains identity/integrity data only; it does not grant authority.

**Step 4: Implement the validator check**

Modify `validators/validate_library.py` to validate the schema/example and add explicit check IDs, expected/actual values, and messages.

**Step 5: Re-run targeted tests**

Expected: PASS for the valid example; expected negative inputs rejected.

---

### Task 3: Add request provenance without making AI authoritative

**Objective:** Bind capabilities in a Selection Request to the concrete Specification revision and acceptance criteria that justify them.

**Files:**
- Create: `integration-templates/selection-request-provenance.schema.json`
- Create: `integration-templates/selection-request-provenance.example.yaml`
- Modify: `schemas/selection-request.schema.json`
- Modify: `pattern_selection/models.py`
- Modify: `pattern_selection/formats.py`
- Modify: `pattern_selection/selection_engine.py`
- Test: `tests/test_request_provenance.py`
- Test: `fixtures/selection/negative/` additional manifests as needed

**Step 1: Write failing tests**

Add tests that a request can include an optional `provenance` object with:

```json
{
  "specification_ref": {
    "relative_path": "specs/password-recovery.md",
    "revision": "<revision-or-digest>",
    "digest": "sha256:<64-hex>"
  },
  "requirement_mappings": [
    {
      "requirement_id": "REQ-AUTH-001",
      "source_locator": "#password-recovery",
      "extracted_capabilities": ["password_recovery"]
    }
  ],
  "extraction_mode": "manual_or_ai_assisted",
  "human_verified": false,
  "scope_expansion_detected": false
}
```

Test that:
- an absolute path is rejected;
- `..` traversal is rejected;
- a capability cannot be attributed to an unknown requirement ID;
- free text cannot be used as a provenance substitute;
- missing provenance remains permitted for standalone library dogfood but produces a visible report warning/decision for AOS consumption.

**Step 2: Confirm tests fail.**

**Step 3: Add a backwards-compatible request field**

Make provenance optional in the base Selection Request so existing fixtures remain valid. Never read the referenced Specification from the Engine. The Engine validates only the structured reference and copies it into the report.

**Step 4: Add report provenance echo**

Extend `schemas/selection-report.schema.json` and `SelectionReport` so canonical reports contain the input provenance, or an explicit `provenance_status: NOT_PROVIDED`.

**Step 5: Verify deterministic output**

Two identical input requests, including provenance, must produce byte-identical canonical JSON.

---

### Task 4: Add a maturity and consumption-policy contract

**Objective:** Prevent `DRAFT` patterns from looking production-ready when consumed by AOS-FARM.

**Files:**
- Create: `integration-templates/selection-consumption-record.schema.json`
- Create: `integration-templates/selection-consumption-record.example.yaml`
- Modify: `schemas/selection-report.schema.json`
- Modify: `pattern_selection/models.py`
- Modify: `pattern_selection/selection_engine.py`
- Modify: `docs/selection-engine.md`
- Modify: `docs/aos-farm-integration-contract.md`
- Test: `tests/test_selection_maturity.py`

**Step 1: Write failing tests**

Test that a report exposes selected pattern maturities and a deterministic aggregate maturity:

```json
{
  "selected_pattern_maturities": {
    "SOL-IDENTITY-PASSWORD-RECOVERY": "DRAFT"
  },
  "selection_consumption": {
    "planning_action": "DRAFT_TASK_GRAPH_ONLY",
    "execution_action": "NOT_AUTHORIZED",
    "human_review_required": true
  }
}
```

Test that:
- `DRAFT` never maps to `execution_action: AUTHORIZED`;
- unknown maturity maps to `UNKNOWN_BLOCKED`;
- library maturity does not assign a Risk Profile;
- library maturity cannot create approval.

**Step 2: Confirm failure.**

**Step 3: Implement only a local selection-policy result**

The library may publish a consumption recommendation but must not change an AOS lifecycle state. Keep the vocabulary local and explicit:

```text
ADVISORY_ONLY
DRAFT_TASK_GRAPH_ONLY
HUMAN_REVIEW_REQUIRED
NOT_AUTHORIZED
UNKNOWN_BLOCKED
```

**Step 4: Document the boundary**

Include the statement:

```text
A consumption recommendation is neither an AOS-FARM lifecycle transition nor human authorization.
```

**Step 5: Re-run tests.**

---

### Task 5: Add a Selection Decision Ledger contract

**Objective:** Keep unresolved product, architecture, and security decisions visible before task generation.

**Files:**
- Create: `integration-templates/selection-decision-ledger.schema.json`
- Create: `integration-templates/selection-decision-ledger.example.yaml`
- Modify: `docs/aos-farm-integration-contract.md`
- Test: `tests/test_integration_templates.py`

**Step 1: Write failing tests**

A ledger entry must include:

```json
{
  "decision_id": "revoke_all_sessions_after_password_reset",
  "selection_report_ref": "relative/path/to/report.json",
  "source_patterns": ["SOL-IDENTITY-PASSWORD-RECOVERY"],
  "question": "Revoke all existing sessions after password reset?",
  "options": ["revoke_all", "revoke_current_only"],
  "safe_default": null,
  "safe_default_applicable": false,
  "blocking": true,
  "authority_required": true,
  "human_decision_status": "UNRESOLVED"
}
```

Test rejection of:
- `human_decision_status: APPROVED` without a separate external human decision reference;
- an agent named as the decision authority;
- an absolute report reference;
- decision status `RESOLVED` with no decision reference.

**Step 2: Implement schema and example.**

**Step 3: Keep this library template non-authoritative.**

It records a decision request. It does not grant approval, execution authority, or Risk Profile assignment.

---

### Task 6: Add Selection-to-Task-Breakdown mapping

**Objective:** Map selected patterns and coverage into DRAFT task candidates without creating an executable Task Brief.

**Files:**
- Create: `integration-templates/selection-to-task-breakdown.schema.json`
- Create: `integration-templates/selection-to-task-breakdown.example.yaml`
- Modify: `docs/aos-farm-integration-contract.md`
- Test: `tests/test_integration_templates.py`

**Step 1: Write failing tests**

Test a mapping includes only:
- `selection_report_ref`;
- `blueprint_ref`;
- pattern IDs;
- proposed task kinds from existing blueprints;
- criterion-to-planned-task mapping;
- `task_breakdown_status: DRAFT`.

Test rejection if it claims:
- `task_brief_created: true`;
- `execution_authorized: true`;
- implementation/evidence completion;
- paths outside the consuming project root.

**Step 2: Implement schema/example.**

**Step 3: Document source-of-truth separation**

```text
Library: recommends patterns and blueprint mapping.
Consuming project: owns task graph and task IDs.
AOS-FARM: owns Controlled Task Brief and human execution authorization.
```

---

### Task 7: Add constrained Router Handoff contract

**Objective:** Ensure the AOS-FARM Router Agent receives only an eligible, governed task reference and cannot reinterpret selection results as authority.

**Files:**
- Create: `integration-templates/selection-router-handoff.schema.json`
- Create: `integration-templates/selection-router-handoff.example.yaml`
- Modify: `docs/aos-farm-integration-contract.md`
- Modify: `docs/selection-engine.md`
- Test: `tests/test_router_handoff_contract.py`

**Step 1: Write failing tests**

The handoff must require:

```json
{
  "task_brief_ref": "relative/path/to/controlled-task-brief.md",
  "selection_report_ref": "relative/path/to/selection-report.json",
  "library_snapshot_ref": "relative/path/to/library-snapshot.json",
  "routing_eligibility": {
    "task_brief_exists": true,
    "selection_blockers_resolved": false,
    "human_execution_authorized": false,
    "allowed_to_route": false
  },
  "router_constraints": {
    "may_choose_executor": false,
    "may_change_patterns": false,
    "may_change_scope": false,
    "may_resolve_decisions": false,
    "may_grant_authority": false
  }
}
```

Test that `allowed_to_route: true` is rejected unless all eligibility flags are true and the separate human authorization reference is present.

**Step 2: Implement schema/example.**

**Step 3: Keep the Router boundary explicit**

The template is an interface contract only. It must not implement routing or model selection in this library.

---

### Task 8: Add library update impact and re-selection contract

**Objective:** Avoid silently reusing reports/task graphs after a library revision changes dependencies, validation obligations, or maturity.

**Files:**
- Create: `integration-templates/library-update-impact.schema.json`
- Create: `integration-templates/library-update-impact.example.yaml`
- Modify: `docs/aos-farm-integration-contract.md`
- Test: `tests/test_integration_templates.py`

**Step 1: Write failing tests**

The template must record previous/candidate snapshot identity, changed pattern IDs, affected reports/task graphs, and whether reselection is required.

Test that no template can claim automatic migration or automatic approval.

**Step 2: Implement schema/example.**

**Step 3: Document update rule**

```text
Explicit update → validate snapshot → calculate impact → re-run selection → human review.
```

Never read moving `main` and never silently change selected pattern versions.

---

### Task 9: Add integration-template validation without executing user work

**Objective:** Extend the existing library validator for static template/schema/example integrity.

**Files:**
- Modify: `validators/validate_library.py`
- Modify: `tests/test_validator.py`
- Modify: `tests/test_integration_templates.py`
- Create: `fixtures/integration/negative/` only if reusable fixture manifests are preferable

**Step 1: Add failing tests**

Cover:
- required integration template files exist;
- valid examples conform to their schemas;
- no absolute path or traversal in reference fields;
- no prohibited authority claims;
- no `APPROVED`, `execution_authorized: true`, or assigned Risk Profile in library-only examples;
- `DRAFT` selection maps to non-authoritative consumption;
- template references are relative and portable;
- no duplicate template IDs.

**Step 2: Implement static validation functions**

Keep the validator static. It must validate contracts and fixtures, not invoke AOS-FARM or execute a consumer task.

**Step 3: Verify JSON output retains structured checks**

Every failure must show `check_id`, `status`, `path`, `expected`, `actual`, and `message`.

---

### Task 10: Update documentation and examples

**Objective:** Make the integration path usable without confusing selection, routing, planning, approval, and execution.

**Files:**
- Create: `integration-templates/README.md`
- Modify: `README.md`
- Modify: `AGENTS.md`
- Modify: `docs/aos-farm-integration-contract.md`
- Modify: `docs/selection-engine.md`
- Modify: `docs/selection-rules.md`
- Modify: `docs/composition-rules.md`

**Step 1: Document the one-way flow**

```text
Specification
→ structured request
→ deterministic selection
→ selection report
→ decision ledger
→ DRAFT task breakdown
→ Controlled Task Brief
→ explicit human execution authorization
→ Router Agent
→ Executor Agent
```

**Step 2: State ownership clearly**

| Artifact / decision | Owner |
|---|---|
| Pattern matching, dependencies, conflicts | Pattern Selection Engine |
| Library revision/digest | Snapshot manifest |
| Unresolved business/security choice | Human Owner |
| Task graph and task IDs | Consuming project |
| Controlled Task Brief / execution authority | AOS-FARM + Human Owner |
| Executor choice after authorization | AOS-FARM Router Agent |

**Step 3: Explicitly list non-goals**

No model routing, agent routing implementation, LLM parsing, execution, approval, Risk Profile assignment, commit, push, merge, or release.

---

# Phase 2 — Library-only validation and dogfood

### Task 11: Test contracts at unit level

**Objective:** Verify each contract independently.

**Files:**
- Test: `tests/test_integration_templates.py`
- Test: `tests/test_request_provenance.py`
- Test: `tests/test_selection_maturity.py`
- Test: `tests/test_router_handoff_contract.py`

**Run:**

```bash
python3 -m unittest discover -s tests -p 'test_integration_templates.py' -v
python3 -m unittest discover -s tests -p 'test_request_provenance.py' -v
python3 -m unittest discover -s tests -p 'test_selection_maturity.py' -v
python3 -m unittest discover -s tests -p 'test_router_handoff_contract.py' -v
```

**Expected:** PASS. No external repo read/write occurs.

---

### Task 12: Run deterministic selection regression scenarios

**Objective:** Confirm integration-field additions do not change existing selection behavior.

**Run:**

```bash
python3 -m pattern_selection.cli select \
  --request examples/selection/password-recovery-request.yaml \
  --registry registry.yaml \
  --output .aos-tmp/password-recovery-a.json --force --json

python3 -m pattern_selection.cli select \
  --request examples/selection/password-recovery-request.yaml \
  --registry registry.yaml \
  --output .aos-tmp/password-recovery-b.json --force --json

cmp -s .aos-tmp/password-recovery-a.json .aos-tmp/password-recovery-b.json
```

Repeat for:
- `examples/selection/transactional-payment-notification.yaml`
- `examples/selection/bulk-messaging.yaml`

**Expected:** Stable Engine status and byte-identical canonical outputs. Any new provenance/maturity fields must be deterministic.

---

### Task 13: Full repository validation

**Objective:** Confirm all existing and new contracts coexist.

**Run:**

```bash
python3 validators/validate_library.py
python3 validators/validate_library.py --json
python3 -m unittest discover -s tests -v
python3 -m pattern_selection.cli --help
git diff --check
git status --short --untracked-files=all
```

**Expected:**
- validator exit `0`;
- test suite exit `0`;
- help exit `0` without Engine execution;
- no whitespace errors;
- `.aos-tmp/` remains ignored;
- no accidental AOS-FARM change.

### Task 14: Architect/auditor review checkpoint

**Objective:** Review the resulting contracts before any AOS-FARM change is proposed.

Review questions:
1. Does any library template create lifecycle authority?
2. Can a DRAFT pattern be mistaken for production-ready?
3. Can selection status become a task/execution authorization?
4. Can the Router receive an unapproved task?
5. Can AI-extracted capabilities silently expand Specification scope?
6. Can a moving library revision alter historical selection reports?
7. Are unknowns and blocking decisions preserved through task planning?

**Stop condition:** Any uncertain answer is `UNKNOWN_BLOCKED` or requires a human decision. Do not proceed to Phase 3.

---

# Phase 3 — Future AOS-FARM adapter (separate authorization required)

> This phase is deliberately **not executable under the current library-only scope**. It requires a new task, a fresh AOS-FARM baseline, explicit allowed files, and separate human execution authorization.

### Task 15: Draft AOS-FARM adapter contract only

**Likely AOS-FARM files — do not modify now:**
- a new adapter documentation/specification path decided by AOS-FARM conventions;
- an extension to the existing task breakdown or intake bridge;
- possibly an executor handoff package extension.

**Required adapter behavior:**

1. Verify pinned local library snapshot manifest.
2. Validate structured request provenance.
3. Invoke `python3 -m pattern_selection.cli select` with no network access.
4. Store canonical request/report in the consuming project state, not `.aos-tmp/`.
5. Create only a decision ledger and DRAFT task breakdown.
6. Fail closed for selection blockers or DRAFT maturity where policy requires review.
7. Do not create a Controlled Task Brief.
8. Do not call Router Agent.

### Task 16: Controlled integration dogfood

Use one read-only scenario:

```text
Password Recovery Specification
→ structured request with provenance
→ pinned snapshot
→ Selection Report
→ Decision Ledger
→ DRAFT task breakdown
```

Required assertions:
- no execution authorization;
- no Risk Profile assignment;
- no router invocation;
- no task execution;
- no commit/push;
- every blocking decision remains visible;
- snapshot digest and report are reproducible.

### Task 17: Separate router eligibility dogfood

Only after a Controlled Task Brief and a documented human execution authorization exist, test that the Router receives a constrained handoff.

Assertions:
- Router may select an executor only;
- Router cannot change patterns, scope, decisions, Risk Profile, or authority;
- absence/ambiguity of authorization results in `BLOCKED` or `HUMAN_REVIEW_REQUIRED`.

---

## Likely files to change in Phase 1

### Create

```text
integration-templates/README.md
integration-templates/library-snapshot-manifest.schema.json
integration-templates/library-snapshot-manifest.example.yaml
integration-templates/selection-request-provenance.schema.json
integration-templates/selection-request-provenance.example.yaml
integration-templates/selection-consumption-record.schema.json
integration-templates/selection-consumption-record.example.yaml
integration-templates/selection-decision-ledger.schema.json
integration-templates/selection-decision-ledger.example.yaml
integration-templates/selection-to-task-breakdown.schema.json
integration-templates/selection-to-task-breakdown.example.yaml
integration-templates/selection-router-handoff.schema.json
integration-templates/selection-router-handoff.example.yaml
integration-templates/library-update-impact.schema.json
integration-templates/library-update-impact.example.yaml
tests/test_integration_templates.py
tests/test_request_provenance.py
tests/test_selection_maturity.py
tests/test_router_handoff_contract.py
```

### Modify

```text
AGENTS.md
README.md
docs/aos-farm-integration-contract.md
docs/composition-rules.md
docs/selection-engine.md
docs/selection-rules.md
schemas/selection-request.schema.json
schemas/selection-report.schema.json
pattern_selection/models.py
pattern_selection/formats.py
pattern_selection/selection_engine.py
validators/validate_library.py
tests/test_validator.py
```

### Must remain unchanged in Phase 1

```text
/Users/muhammed/Documents/GitHub/AOS-FARM/**
```

---

## Acceptance criteria

Phase 1 is technically complete only when:

- [ ] Every selected report can identify its library snapshot and report the maturity of selected patterns.
- [ ] A request can optionally carry validated, non-authoritative Specification provenance.
- [ ] Existing request fixtures remain backwards compatible.
- [ ] DRAFT patterns can result in planning guidance but never execution authorization.
- [ ] Unresolved decisions can be recorded in a structured decision ledger.
- [ ] Pattern-to-blueprint mapping produces DRAFT planning only.
- [ ] Router handoff cannot be eligible without an externally referenced human execution authorization.
- [ ] Snapshot updates require explicit impact analysis and reselection.
- [ ] All paths are relative, root-bounded, and traversal-safe.
- [ ] New static validator checks and negative fixtures pass.
- [ ] Existing Engine dogfood scenarios remain deterministic.
- [ ] AOS-FARM is unchanged.
- [ ] No commit, push, merge, release, approval, or Risk Profile assignment occurred.

---

## Risks and decisions requiring human review

| Decision | Why human review is needed |
|---|---|
| Final maturity vocabulary | `DRAFT` is current; introducing `REVIEWED`/`APPROVED_FOR_USE` changes governance semantics. |
| Where consumer canonical reports live | It must align with AOS-FARM project-state conventions. |
| Whether provenance becomes mandatory | Mandatory provenance improves traceability but could break standalone library use. |
| Who can mark a decision ledger item resolved | Must remain human/external governance authority, not Engine or Router. |
| Router eligibility definition | It depends on AOS-FARM’s canonical execution authorization fields. |
| Future adapter location and runtime model | Must be decided in AOS-FARM under a separate protected-scope task. |

---

## Human checkpoints

1. **Contract checkpoint:** approve/revise the P0 artifact list and maturity policy before implementation.
2. **Library code review:** review schemas, validator checks, tests, and docs after Phase 1.
3. **Commit decision:** separate authorization; not included in this plan.
4. **Push decision:** separate authorization; not included in this plan.
5. **AOS-FARM integration decision:** approve a new, separately scoped task only after Phase 1 is accepted.
6. **Future AI capability-extraction decision:** separate design/authorization after deterministic consumption is proven.
