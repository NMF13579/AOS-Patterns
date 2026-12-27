# Capacity, Cost, and Scaling

This chapter helps the agent explain why a system slows down, gets expensive, or needs more resources.

## Concepts

- **Capacity**: how much workload the system can handle.
- **Scaling**: adding or reducing resources to match demand.
- **Horizontal scaling**: add more instances.
- **Vertical scaling**: give one instance more power.
- **Cost control**: keeping infrastructure spending reasonable.

## What the agent should help with

- determining whether the system is overloaded;
- separating traffic spikes from real failures;
- explaining when scaling is appropriate;
- warning when a fix could increase cost.

## Good advice pattern

1. identify the symptom
2. check if it is temporary or sustained
3. compare with normal usage
4. choose the smallest safe adjustment
5. verify after the change

## Non-programmer explanation

> "The system is under more load than usual, so we may need to give it more room or reduce the amount of work it is doing."
