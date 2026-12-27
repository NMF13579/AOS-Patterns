# Security, Secrets, and Access

This chapter helps the agent explain access control and secret handling in simple terms.

## Core concepts

- **Secret**: a private value like an API key, token, or password.
- **Access control**: who is allowed to do what.
- **Least privilege**: give only the access needed.
- **Rotation**: replacing a secret with a new one.
- **Revocation**: disabling an old secret or access path.

## What the agent should check

- whether a secret may have been exposed;
- whether access should be reduced;
- whether credentials need rotation;
- whether logs or screenshots revealed private data;
- whether the user wants to understand or to act.

## Safety rules

- never ask the user to paste secrets into chat;
- never repeat private values back verbatim;
- recommend rotation if exposure is suspected;
- keep guidance concrete and reversible.

## For non-programmers

Explain access as:
> "This is who is allowed in and what they can do."

Explain a secret as:
> "A private key that proves the service is allowed to connect."
