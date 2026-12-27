# Engineering principles and v0.4 pilot

Status: DRAFT, advisory only. Existing AOS-MD route and project rules stay authoritative. Select only concrete applicable capabilities, not the entire catalog. Do not equate reader token/byte counts with account usage.

## Principles applied by evidence

- **KISS/YAGNI**: select the simplest mechanism that meets current constraints. Add a broker, shared cache, service or abstraction only after an observed need and a test. Avoid speculative framework layers. Prefer existing standard tools.
- **DRY**: remove duplicated knowledge when a shared rule and change lifecycle are proven. Duplication of superficially similar code with independent reasons to change may be cheaper than premature coupling.
- **SOLID**: one coherent reason to change; stable extension boundaries only when needed; substitutions preserve behavioral contracts; small interfaces reflect real consumers; core rules do not depend on transport/storage details. Not an instruction to create classes/interfaces for every operation.
- **Safe refactoring**: preserve observable behavior and project data; add characterization and negative tests first; change small slices, measure, stop on regressions. Use the existing repo layout and avoid moving tests away from discovery paths without checks.

## Scope and application

- Tiny reversible UI/text change: focused checks; no automatic full-catalog loading or manual walkthrough.
- New or amended journey: assert functional outcome in the browser, compare affected visual states, check responsive/accessibility risks, use an independent browser audit if justified.
- Critical/new high-risk or physical-device interaction: retain actual human/device evidence where the project requires it; an automated PASS or emulator is not user acceptance.

The 22 new SOL cards are advice, not a second UX skeleton or agent controller. The existing UX registry contains 92 entries and continues structural review; known unlinked SOL patterns remain explicitly unknown in that engine. No claim of WCAG certification, production acceptance, or automatic authority.

## Repeatable pilot

Freeze one substantive and one trivial assignment per actual receiving project (eight tasks). For each substantive scenario compare the 0.3.0 and 0.4.0 catalogs using the same scope, role, input, and acceptance criteria. Record selected IDs, loaded card text bytes (or measured tokens), omitted critical checks, irrelevant recommendations, rework and time. For trivial tasks expect no unrelated card loading. Require exact identity and no authority on all reports. Count independently observed, not merely claimed, outcomes. Use separate agents and blinded review if available; deterministic capability selection alone is not evidence that an agent inferred the correct capabilities from free text.

UI pilot: Hospify and EQ; on isolated synthetic fixtures use fixed known defects (overflow, overlapping CTA, missing label/focus/error status, stale/offline states, hidden unauthorized action) and clean scenarios. Same viewport/state, no mutation in production. For each check record defect type, expected/observed, screenshots/trace, false positives, missed defects by severity, time spent and person-minutes. 70–80% less manual time is an experimental target, not a measured result. No increase in missed severe defects; physical-phone and user experience acceptance remain separate. Only update visual baselines with explicit review of expected differences.

Primary references: `REF_EAA`, `REF_MONOLITH`, `REF_TEST_PYRAMID`, `REF_DORA_CI`, `REF_WAI_TOOLS`, `REF_PW_BEST`, `REF_PW_VISUAL`, `REF_PW_A11Y`, `REF_PW_EMULATION` in provenance/sources.yaml.
