# UX Library Overview

The UX Completeness and Recommendation Library reviews a structured Project UX Skeleton and returns a deterministic advisory report.

## What it checks

- page completeness
- flow completeness
- element obligations
- state coverage
- actor/page access consistency
- failure paths
- accessibility obligations are reference-only; the current deterministic engine does not verify them
- Solution Pattern to UX links

## What it does not do

- it does not update the project;
- it does not store human decisions;
- it does not grant approval;
- it does not assign Risk Profile;
- it does not manage lifecycle;
- it does not generate code or design-system components.

## Difference from a design system

This library stores normalized UX knowledge and completeness rules, not a component library, visual language, or final style system.

## PASS is not approval

A validator PASS only means the library contract is internally consistent. It is not project approval and gives no execution authority.

## Adding new UX sections

When expanding the UX knowledge area with a new category, family, or executable review rule, follow `docs/library-evolution-algorithm.md` first and keep the result advisory-only.
