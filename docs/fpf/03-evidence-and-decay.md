# Evidence and Decay

FPF treats evidence as something with weight and time sensitivity.

## Weakest-link principle

The source material describes a weakest-link rule:

> the reliability of a decision is determined by the least reliable evidence it depends on.

A simple expression of that idea is:

```text
R_eff = min(evidence scores)
```

The practical meaning is simple:
- one weak source can limit the whole conclusion;
- many strong sources do not automatically erase a bad one;
- confidence should not be averaged blindly.

## Why that matters

This keeps the system honest about mixed evidence quality.
It prevents a polished answer from hiding a weak foundation.

## Evidence decay

The source material also introduces **temporal validity**.

Each evidence item can have a `valid_until`-style limit. When that time passes:
- the evidence should no longer be treated as fresh;
- the dependent conclusion should be revalidated;
- reliability should drop until the evidence is checked again.

## Practical interpretation

For an implementation, this means the agent should:
- track timestamps or validity windows;
- mark stale evidence as stale rather than silently reusing it;
- force re-review when evidence expires;
- separate "unknown" from "incorrect".
