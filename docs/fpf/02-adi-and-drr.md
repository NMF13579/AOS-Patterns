# ADI Cycle and DRR

FPF organizes reasoning as a three-step cycle.

| Stage | Meaning | Output status |
|---|---|---|
| Abduction | Generate candidate hypotheses | tentative |
| Deduction | Check whether the hypothesis follows from rules and constraints | verified logically |
| Induction | Compare with evidence from reality | empirically supported |

## Abduction

Abduction is the hypothesis-generating step.

At this stage the agent is allowed to suggest ideas, but those ideas are still only candidates. They should not be mistaken for facts.

## Deduction

Deduction checks whether a candidate can be derived from the available rules, definitions, and constraints.

This step is about internal consistency:
- does the reasoning hold together?
- do the pieces fit?
- is the claim compatible with the known structure?

## Induction

Induction asks whether the idea is supported by real evidence.

This is where the framework pushes the agent to attach the claim to observed facts, not just logic.

## Decision Rationale Record

The source material describes a **Decision Rationale Record (DRR)** as a richer version of an ADR.

A DRR is meant to keep:
- the decision itself;
- the reasoning chain;
- evidence validity;
- dependency links;
- confidence or reliability notes.

## Why DRR matters

DRR is useful when a project needs more than a yes/no decision. It helps preserve the reasoning trail so later reviewers can see:
- what was assumed;
- what was proven;
- what was only hypothesized;
- what evidence needs re-checking.
