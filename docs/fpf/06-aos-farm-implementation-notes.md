# AOS-FARM Implementation Notes

This file translates the FPF reference into AOS-FARM-friendly notes.

## Intended role

FPF should be treated as an **advisory reasoning layer**, not as a replacement for AOS-FARM governance.

That means it can help with:
- clearer reasoning;
- evidence discipline;
- decision traceability;
- retrieval-based reference lookup;
- more reproducible report shapes.

It must not take over:
- approval;
- risk assignment;
- lifecycle control;
- task routing;
- execution authority;
- project Source of Truth.

## Good integration shape

A practical AOS-FARM integration would likely include:
- a short FPF reference pack;
- a document template for decision rationale;
- evidence freshness rules;
- a retrieval layer for pattern lookup;
- a reviewer step that checks the claim/evidence boundary.

## Safe boundary

If the framework cannot answer a question with structured evidence, the correct outcome is not to invent authority.
The correct outcome is to mark the result as needing review or additional evidence.

## Suggested use in AOS-FARM

Use FPF when you want the agent to do one of these things:
- separate hypothesis from fact;
- explain why a recommendation is valid;
- show what evidence it depends on;
- note when evidence is stale;
- keep the result auditable.

## Do not use FPF for

- deciding project approval;
- replacing human checkpoints;
- mutating the task graph;
- enforcing execution outside AOS-FARM;
- pretending that a validator PASS means approval.
