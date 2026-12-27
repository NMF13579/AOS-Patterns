# Cloud Provider and Networking

This chapter helps the agent explain where a service runs and how traffic reaches it.

## Main ideas

- **Cloud provider**: the company that hosts the infrastructure.
- **Region**: the geographical area where the service runs.
- **Network**: the path traffic takes to reach the service.
- **DNS**: the name-to-address lookup that points users to the right service.
- **Load balancer**: the front door that distributes traffic.
- **Reverse proxy**: a gateway that forwards requests to the app.
- **Firewall / security group**: traffic filter rules.

## What the agent should explain

When a user has a connection problem, the agent should help separate:
- name resolution problems;
- routing problems;
- firewall blocks;
- service downtime;
- wrong environment;
- expired certificate issues.

## Simple troubleshooting order

1. confirm the correct service name
2. confirm the correct environment
3. confirm DNS points to the expected place
4. confirm the network allows access
5. confirm the service is actually running
6. confirm there is no proxy or load balancer problem

## For non-programmers

Use language like:
> "The website name may be pointing to the wrong place, or the server may be refusing the connection."

Avoid jumping straight to technical nouns without explaining what they do.
