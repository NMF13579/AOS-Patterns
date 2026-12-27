---
{
  "pattern_id": "SOL-RELIABILITY-CACHE-ASIDE",
  "title": "Cache-Aside & Freshness",
  "category": "reliability",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Cache-Aside & Freshness: решить наблюдаемую проблему без обязательного усложнения продукта.",
  "problem": "Повторные дорогие чтения замедляют работу; кэш может вернуть устаревшие или чужие сведения.",
  "applies_when": "Измерено дорогое повторяемое чтение и допустим определённый срок устаревания.",
  "does_not_apply_when": "Неподтверждённое узкое место или данные/права, требующие свежей проверки каждый раз.",
  "prerequisites": [
    "decision:freshness_scope_and_benchmark_defined"
  ],
  "required_user_flows": [
    "Пользователь получает актуально разрешённый результат быстрее; при истечении кэша вновь читает источник."
  ],
  "required_invariants": [
    "Источник истины не кэш; ключ включает требуемый scope/версию; TTL и invalidation определены; не обслуживать отозванное право из кэша."
  ],
  "required_components": [
    "Authoritative store; key+TTL; miss retrieval; write invalidation; metrics."
  ],
  "required_state": [
    "Hit/miss/stale/invalidated; unavailable."
  ],
  "required_failure_paths": [
    "Cache stampede, неправильный ключ, stale after update/revocation, outage."
  ],
  "required_security": [
    "Изоляция по субъекту/организации и перепроверка доступа при необходимости; не кэшировать secrets."
  ],
  "required_privacy": [
    "Минимальные поля, политика хранения и удаления."
  ],
  "required_observability": [
    "Hit ratio, invalidations, stale cases, p95 before/after."
  ],
  "required_accessibility": [
    "Если продукт допускает stale result, показывать возраст или статус."
  ],
  "implementation_variants": [
    "Не кэшировать; in-process cache; shared cache только при необходимости разных экземпляров."
  ],
  "required_decisions": [
    "freshness_scope_and_benchmark_defined"
  ],
  "safe_defaults": [
    "Не выбирать паттерн без подтверждённой применимости и наблюдаемой потребности."
  ],
  "forbidden_shortcuts": [
    "Redis по умолчанию; одинаковый ключ для разных организаций; бессрочный cache прав."
  ],
  "anti_patterns": [
    "Redis по умолчанию; одинаковый ключ для разных организаций; бессрочный cache прав."
  ],
  "required_tasks": [
    "Зафиксировать применимость и решение: freshness_scope_and_benchmark_defined.",
    "Выбрать минимальный вариант: Не кэшировать; in-process cache; shared cache только при необходимости разных экземпляров.",
    "Проверить положительный исход и отказ: Повтор чтения быстрее в зафиксированной нагрузке и сохраняет correct result. / Изменение/отзыв права, чужой scope, cache outage не раскрывают или не искажают результат."
  ],
  "conditional_tasks": [
    "При масштабировании проверить stampede и invalidation между экземплярами."
  ],
  "ordering_constraints": [
    "Определить границы и ожидаемое поведение до реализации; проверять фактический эффект."
  ],
  "split_conditions": [
    "Разделять задачи с разной границей риска или отдельным эффектом."
  ],
  "merge_conditions": [
    "Объединять при одном исходе, одинаковых рисках и проверках."
  ],
  "required_validation": [
    "Повтор чтения быстрее в зафиксированной нагрузке и сохраняет correct result.",
    "Изменение/отзыв права, чужой scope, cache outage не раскрывают или не искажают результат."
  ],
  "conditional_validation": [
    "При масштабировании проверить stampede и invalidation между экземплярами."
  ],
  "evidence_expectations": [
    "Версия и наблюдаемый исход: Повтор чтения быстрее в зафиксированной нагрузке и сохраняет correct result.",
    "Отрицательный контроль: Изменение/отзыв права, чужой scope, cache outage не раскрывают или не искажают результат.",
    "Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-CROSS-TENANT-ISOLATION",
    "SOL-CROSS-OBSERVABILITY"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Связанные карточки выбираются только по собственным требованиям. Не создавать общий обязательный набор, не менять полномочия, решения проекта и процесс AOS-MD.",
  "source_ids": [
    "REF_CLOUD_PATTERNS",
    "REF_TENANT"
  ],
  "sources": [
    "REF_CLOUD_PATTERNS",
    "REF_TENANT"
  ],
  "last_reviewed": "2026-12-27"
}
---

## Назначение

Cache-Aside & Freshness: решить наблюдаемую проблему без обязательного усложнения продукта.

## Проблема

Повторные дорогие чтения замедляют работу; кэш может вернуть устаревшие или чужие сведения.

## Когда применять

Измерено дорогое повторяемое чтение и допустим определённый срок устаревания.

## Когда не применять

Неподтверждённое узкое место или данные/права, требующие свежей проверки каждый раз.

## Пользовательские сценарии

Пользователь получает актуально разрешённый результат быстрее; при истечении кэша вновь читает источник.

## Инварианты

Источник истины не кэш; ключ включает требуемый scope/версию; TTL и invalidation определены; не обслуживать отозванное право из кэша.

## Архитектурная схема

Authoritative store; key+TTL; miss retrieval; write invalidation; metrics.

## Данные и состояния

Hit/miss/stale/invalidated; unavailable.

## Failure paths

Cache stampede, неправильный ключ, stale after update/revocation, outage.

## Security

Изоляция по субъекту/организации и перепроверка доступа при необходимости; не кэшировать secrets.

## Privacy

Минимальные поля, политика хранения и удаления.

## Наблюдаемость

Hit ratio, invalidations, stale cases, p95 before/after.

## Accessibility

Если продукт допускает stale result, показывать возраст или статус.

## Варианты реализации

Не кэшировать; in-process cache; shared cache только при необходимости разных экземпляров.

## Trade-offs

Ускорение при повторениях, риск stale и дополнительный storage; бенчмарк обязателен.

## Anti-patterns

Redis по умолчанию; одинаковый ключ для разных организаций; бессрочный cache прав.

## Декомпозиция задач

- Зафиксировать применимость и решение: freshness_scope_and_benchmark_defined.
- Выбрать минимальный вариант: Не кэшировать; in-process cache; shared cache только при необходимости разных экземпляров.
- Проверить положительный исход и отказ: Повтор чтения быстрее в зафиксированной нагрузке и сохраняет correct result. / Изменение/отзыв права, чужой scope, cache outage не раскрывают или не искажают результат.

## Проверки

- Повтор чтения быстрее в зафиксированной нагрузке и сохраняет correct result.
- Изменение/отзыв права, чужой scope, cache outage не раскрывают или не искажают результат.
- Conditional · При масштабировании проверить stampede и invalidation между экземплярами.

## Evidence expectations

- Версия и наблюдаемый исход: Повтор чтения быстрее в зафиксированной нагрузке и сохраняет correct result.
- Отрицательный контроль: Изменение/отзыв права, чужой scope, cache outage не раскрывают или не искажают результат.
- Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение.

## Связанные паттерны

- SOL-CROSS-TENANT-ISOLATION
- SOL-CROSS-OBSERVABILITY

## Источники

- REF_CLOUD_PATTERNS
- REF_TENANT
