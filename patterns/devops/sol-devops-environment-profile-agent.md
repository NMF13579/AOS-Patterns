---
{
  "pattern_id": "SOL-DEVOPS-ENVIRONMENT-PROFILE-AGENT",
  "title": "DevOps Environment Profile Agent",
  "category": "devops",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Capture a provider- or service-specific DevOps environment once, normalize it into a local profile, and reuse that profile before consulting external documentation again.",
  "problem": "Agents that work across providers and services can waste time, miss version context, or act unsafely if they keep re-reading the web and do not preserve a local environment profile.",
  "applies_when": "A DevOps task depends on a specific provider, host, platform, or service and the agent needs to learn the environment before taking operational steps.",
  "does_not_apply_when": "The task is generic research, the provider is already fully known from a current local profile, or no external environment knowledge is needed.",
  "prerequisites": [
    "provider or service identified",
    "official documentation sources available",
    "local scratch workspace available",
    "project documentation workspace available"
  ],
  "required_user_flows": [
    "identify provider and service",
    "check for an existing local profile",
    "capture official documentation",
    "store raw capture in temporary scratch",
    "normalize the capture into a reusable profile",
    "reuse the local profile on later tasks",
    "refresh the profile when the source changes",
    "verify with read-only or dry-run checks before a risky action"
  ],
  "required_invariants": [
    "one local profile per environment identifier",
    "raw capture is never the canonical source of truth",
    "official documentation is the preferred source",
    "local profile is read before the web is consulted again",
    "risky actions require a verification step",
    "profile freshness is recorded"
  ],
  "required_components": [
    "environment identifier resolver",
    "official documentation retriever",
    "temporary scratch capture area",
    "profile normalizer",
    "freshness checker",
    "read-only or dry-run verifier"
  ],
  "required_state": [
    "missing profile",
    "raw capture",
    "normalized profile",
    "fresh profile",
    "stale profile",
    "verification pending",
    "verified action"
  ],
  "required_failure_paths": [
    "provider ambiguous",
    "official documentation unavailable",
    "network or fetch failure",
    "source version conflict",
    "profile stale or incomplete",
    "verification fails",
    "risky action requested without profile"
  ],
  "required_security": [
    "do not store secrets in the profile",
    "prefer official documentation over unofficial tutorials",
    "redact tokens, keys, and credentials from capture material",
    "fail closed if the environment is still ambiguous",
    "verify before dangerous changes"
  ],
  "required_privacy": [
    "avoid storing personal data unless strictly needed for the environment",
    "avoid storing credentials in clear text",
    "keep the profile limited to operational facts",
    "separate temporary capture from the normalized profile"
  ],
  "required_observability": [
    "capture timestamp",
    "source URLs",
    "provider or service version",
    "profile refresh count",
    "verification result",
    "last successful read-only check"
  ],
  "required_accessibility": [
    "plain-language environment summary",
    "clear next-step prompts",
    "simple explanation of what changed and why",
    "non-technical safe-step wording where possible"
  ],
  "implementation_variants": [
    "single profile per provider",
    "profile per provider and service pair",
    "profile per project environment",
    "profile split by operational domain such as deploy, backup, or monitoring"
  ],
  "required_decisions": [
    "profile granularity",
    "storage location for normalized profile",
    "temporary scratch retention policy",
    "source whitelist",
    "refresh threshold",
    "verification policy"
  ],
  "safe_defaults": [
    "read local profile first",
    "capture only official sources",
    "keep raw capture temporary",
    "treat stale profiles as refresh candidates",
    "use read-only or dry-run verification before risky action",
    "fail closed on ambiguity"
  ],
  "forbidden_shortcuts": [
    "treating memory as source of truth",
    "treating raw capture as canonical",
    "acting before verification",
    "using unofficial sources as the basis for operations",
    "storing secrets in repo text",
    "skipping profile refresh when the source version changes"
  ],
  "anti_patterns": [
    "large unstructured doc dump instead of a compact profile",
    "local cache that is never refreshed",
    "browser wandering without source discipline",
    "mixing scratch notes with canonical profile text",
    "operational action without a read-only check"
  ],
  "required_tasks": [
    "define environment identifier rules",
    "capture official documentation",
    "normalize the capture into a reusable profile",
    "record source URLs and timestamps",
    "wire the local-first read path",
    "add profile refresh logic",
    "add verification before risky actions",
    "add positive and negative tests"
  ],
  "conditional_tasks": [
    "if a provider version changes often, add a refresh reminder",
    "if the service has sensitive operations, add a stricter verification gate",
    "if multiple services share one provider, add a shared provider summary plus service-specific notes"
  ],
  "ordering_constraints": [
    "identify environment before retrieval",
    "read local profile before web retrieval",
    "capture before normalization",
    "normalize before reuse",
    "verify before risky action",
    "update profile after successful verification if facts changed"
  ],
  "split_conditions": [
    "split when provider policies and service policies diverge",
    "split when separate operational domains need different freshness windows",
    "split when one profile would become too large to scan quickly"
  ],
  "merge_conditions": [
    "merge when environments share the same provider rules and operational constraints",
    "merge when service-specific notes are too small to justify separate profiles"
  ],
  "required_validation": [
    "profile is created from official sources",
    "local profile is reused on a repeat task",
    "stale profile triggers refresh",
    "unknown provider is blocked until clarified",
    "read-only or dry-run check happens before a risky action",
    "source URLs and timestamps are present"
  ],
  "conditional_validation": [
    "provider-specific command examples are checked if stored",
    "security-sensitive notes are redacted if they contain sensitive identifiers"
  ],
  "evidence_expectations": [
    "profile markdown with concise summary",
    "structured facts JSON",
    "source list with official URLs",
    "risk notes showing unsafe assumptions",
    "verification log for a read-only or dry-run check"
  ],
  "required_patterns": [
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "related_patterns": [
    "SOL-CROSS-IDEMPOTENCY",
    "SOL-CROSS-RETRY",
    "SOL-CROSS-AUDIT-LOGGING"
  ],
  "incompatible_patterns": [
    "automatic action without profile check",
    "raw scratch treated as canonical",
    "unbounded unofficial web scraping as primary source",
    "secret material stored in the profile",
    "versionless environment memory"
  ],
  "composition_notes": "Pairs well with audit logging, retry, and idempotency because capture and refresh steps may repeat. The pattern stays advisory-only: it stores environment facts locally, but it does not grant execution authority.",
  "source_ids": [
    "OWASP_LOGGING_CHEATSHEET",
    "RFC_9110",
    "NIST_SP_800_63B"
  ],
  "last_reviewed": "2026-07-14T12:58:47Z",
  "sources": [
    "OWASP_LOGGING_CHEATSHEET",
    "RFC_9110",
    "NIST_SP_800_63B"
  ]
}
---

## Назначение

Capture a provider- or service-specific DevOps environment once, normalize it into a local profile, and reuse that profile before consulting external documentation again.

## Проблема

Agents that work across providers and services can waste time, miss version context, or act unsafely if they keep re-reading the web and do not preserve a local environment profile.

## Когда применять

A DevOps task depends on a specific provider, host, platform, or service and the agent needs to learn the environment before taking operational steps.

## Когда не применять

The task is generic research, the provider is already fully known from a current local profile, or no external environment knowledge is needed.

## Пользовательские сценарии

- identify provider and service
- check for an existing local profile
- capture official documentation
- store raw capture in temporary scratch
- normalize the capture into a reusable profile
- reuse the local profile on later tasks
- refresh the profile when the source changes
- verify with read-only or dry-run checks before a risky action

## Инварианты

- one local profile per environment identifier
- raw capture is never the canonical source of truth
- official documentation is the preferred source
- local profile is read before the web is consulted again
- risky actions require a verification step
- profile freshness is recorded

## Архитектурная схема

This pattern uses explicit components: environment identifier resolver, official documentation retriever, temporary scratch capture area, profile normalizer, freshness checker, read-only or dry-run verifier.

## Данные и состояния

- missing profile
- raw capture
- normalized profile
- fresh profile
- stale profile
- verification pending
- verified action

## Failure paths

- provider ambiguous
- official documentation unavailable
- network or fetch failure
- source version conflict
- profile stale or incomplete
- verification fails
- risky action requested without profile

## Security

- do not store secrets in the profile
- prefer official documentation over unofficial tutorials
- redact tokens, keys, and credentials from capture material
- fail closed if the environment is still ambiguous
- verify before dangerous changes

## Privacy

- avoid storing personal data unless strictly needed for the environment
- avoid storing credentials in clear text
- keep the profile limited to operational facts
- separate temporary capture from the normalized profile

## Наблюдаемость

- capture timestamp
- source URLs
- provider or service version
- profile refresh count
- verification result
- last successful read-only check

## Accessibility

- plain-language environment summary
- clear next-step prompts
- simple explanation of what changed and why
- non-technical safe-step wording where possible

## Варианты реализации

- single profile per provider
- profile per provider and service pair
- profile per project environment
- profile split by operational domain such as deploy, backup, or monitoring

## Trade-offs

- profile granularity
- storage location for normalized profile
- temporary scratch retention policy
- source whitelist
- refresh threshold
- verification policy

## Anti-patterns

- large unstructured doc dump instead of a compact profile
- local cache that is never refreshed
- browser wandering without source discipline
- mixing scratch notes with canonical profile text
- operational action without a read-only check

## Декомпозиция задач

- define environment identifier rules
- capture official documentation
- normalize the capture into a reusable profile
- record source URLs and timestamps
- wire the local-first read path
- add profile refresh logic
- add verification before risky actions
- add positive and negative tests

## Проверки

- profile is created from official sources
- local profile is reused on a repeat task
- stale profile triggers refresh
- unknown provider is blocked until clarified
- read-only or dry-run check happens before a risky action
- source URLs and timestamps are present

## Evidence expectations

- profile markdown with concise summary
- structured facts JSON
- source list with official URLs
- risk notes showing unsafe assumptions
- verification log for a read-only or dry-run check

## Связанные паттерны

- SOL-CROSS-IDEMPOTENCY
- SOL-CROSS-RETRY
- SOL-CROSS-AUDIT-LOGGING
- automatic action without profile check
- raw scratch treated as canonical
- unbounded unofficial web scraping as primary source
- secret material stored in the profile
- versionless environment memory

## Источники

- OWASP_LOGGING_CHEATSHEET
- RFC_9110
- NIST_SP_800_63B
