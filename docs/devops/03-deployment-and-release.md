# Deployment and Release

This document helps the agent guide a user through deploying software safely.

## What deployment means

Deployment is putting a new version into a running environment.

## What the agent should check before deployment

- target environment
- version or build to deploy
- change summary
- dependency risk
- database migration risk
- rollback path
- verification plan

## Safe deployment sequence

1. confirm the target
2. confirm the version
3. confirm the change scope
4. check whether the deployment is reversible
5. deploy
6. verify health
7. compare expected vs actual behaviour
8. rollback if verification fails

## Release guidance for non-programmers

For a non-programmer, the agent should explain a release as:
> "We are replacing the current running version with a new one and then checking that the service still works."

## Release validation

After deployment, verify:
- service is up;
- key pages or APIs respond;
- logs show no new errors;
- important user flows still work;
- metrics are not degrading.
