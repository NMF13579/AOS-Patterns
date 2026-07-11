# Composition Rules

Composition rules define how a selected primary pattern grows into a safe, non-contradictory set.

## Composition order

1. primary patterns
2. required_patterns
3. required_patterns of required_patterns
4. validation obligations
5. coverage matrix

## Hard checks

- prerequisites must be satisfied;
- incompatible patterns must not coexist;
- required patterns cannot be silently skipped;
- dependency cycles block the result;
- excluded required patterns block the result.

## Soft outcomes

If a safe default exists and does not change product meaning or protected boundaries, the engine may record it as a decision candidate. Otherwise it remains unresolved.

## Selection vs implementation

Selection planning does **not** mean implementation, validation evidence, approval, or release.

## Consumption boundary

Composition output may feed a decision ledger and a draft task breakdown, but it must not create a Controlled Task Brief, execution authorization, or router eligibility by itself.
