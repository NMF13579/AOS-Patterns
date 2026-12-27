# Monitoring and Observability

Monitoring tells you whether something is wrong.
Observability helps you understand why.

## What to look at

- logs
- metrics
- traces
- dashboards
- alerts
- uptime checks
- error reports

## What the agent should explain

The agent should be able to say:
- whether the system is healthy;
- what signal shows the problem;
- whether the issue is isolated or widespread;
- whether the problem is new or already known;
- which next check is most useful.

## Good monitoring habits

- watch user-facing symptoms first;
- avoid metric overload;
- compare current values with normal baseline;
- use trends, not one datapoint;
- treat alerts as clues, not final answers.

## For non-programmers

Explain an alert as:
> "The system is warning us that a condition crossed a threshold. We still need to check whether users are actually affected."
