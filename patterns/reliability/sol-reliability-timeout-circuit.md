---
{
  "pattern_id": "SOL-RELIABILITY-TIMEOUT-CIRCUIT",
  "title": "Timeout & Circuit Breaker",
  "category": "reliability",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Timeout & Circuit Breaker: решить наблюдаемую проблему без обязательного усложнения продукта.",
  "problem": "Недоступная зависимость занимает ресурсы или вызывает лавину повторов.",
  "applies_when": "Есть внешний сервис с измеряемыми timeout и устойчивыми отказами.",
  "does_not_apply_when": "Всё выполняется локально быстро; нет риска каскадного отказа; простой deadline достаточен.",
  "prerequisites": [
    "decision:dependency_deadline_and_failure_defined"
  ],
  "required_user_flows": [
    "Пользователь получает своевременный успех либо понятный отказ, уже выполненный эффект не дублируется."
  ],
  "required_invariants": [
    "Deadline ограничивает ожидание; повтор только после временной ошибки; breaker прекращает бесполезные вызовы; unknown effect requires reconciliation."
  ],
  "required_components": [
    "Client deadline; bounded retry policy; optional breaker, health and metrics."
  ],
  "required_state": [
    "Closed/open/half-open для breaker; timeout/terminal/unknown outcome."
  ],
  "required_failure_paths": [
    "Лавина retries, stuck half-open, сетевой timeout после commit."
  ],
  "required_security": [
    "Timeout не разрешает обход проверки прав; fallback не раскрывает stale private content."
  ],
  "required_privacy": [
    "В ошибках не выводить секреты или payload."
  ],
  "required_observability": [
    "Timeout rate, breaker transitions, latency и recovery."
  ],
  "required_accessibility": [
    "Чёткое состояние, без вечного spinner."
  ],
  "implementation_variants": [
    "Простой timeout+ограниченный retry; breaker только если наблюдается persistent failure."
  ],
  "required_decisions": [
    "dependency_deadline_and_failure_defined"
  ],
  "safe_defaults": [
    "Не выбирать паттерн без подтверждённой применимости и наблюдаемой потребности."
  ],
  "forbidden_shortcuts": [
    "Универсальный бесконечный retry; считать timeout отсутствием эффекта."
  ],
  "anti_patterns": [
    "Универсальный бесконечный retry; считать timeout отсутствием эффекта."
  ],
  "required_tasks": [
    "Зафиксировать применимость и решение: dependency_deadline_and_failure_defined.",
    "Выбрать минимальный вариант: Простой timeout+ограниченный retry; breaker только если наблюдается persistent failure.",
    "Проверить положительный исход и отказ: Синтетический временный сбой восстанавливается в deadline, persistent failure ограничивает вызовы. / Постоянный отказ и неизвестный эффект не ведут к бесконечным/дублирующим действиям."
  ],
  "conditional_tasks": [
    "Если breaker нужен, проверить half-open и bounded probes."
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
    "Синтетический временный сбой восстанавливается в deadline, persistent failure ограничивает вызовы.",
    "Постоянный отказ и неизвестный эффект не ведут к бесконечным/дублирующим действиям."
  ],
  "conditional_validation": [
    "Если breaker нужен, проверить half-open и bounded probes."
  ],
  "evidence_expectations": [
    "Версия и наблюдаемый исход: Синтетический временный сбой восстанавливается в deadline, persistent failure ограничивает вызовы.",
    "Отрицательный контроль: Постоянный отказ и неизвестный эффект не ведут к бесконечным/дублирующим действиям.",
    "Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-CROSS-RETRY",
    "SOL-CROSS-IDEMPOTENCY",
    "SOL-CROSS-OBSERVABILITY"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Связанные карточки выбираются только по собственным требованиям. Не создавать общий обязательный набор, не менять полномочия, решения проекта и процесс AOS-MD.",
  "source_ids": [
    "REF_CLOUD_PATTERNS",
    "REF_BREAKER"
  ],
  "sources": [
    "REF_CLOUD_PATTERNS",
    "REF_BREAKER"
  ],
  "last_reviewed": "2026-12-27"
}
---

## Назначение

Timeout & Circuit Breaker: решить наблюдаемую проблему без обязательного усложнения продукта.

## Проблема

Недоступная зависимость занимает ресурсы или вызывает лавину повторов.

## Когда применять

Есть внешний сервис с измеряемыми timeout и устойчивыми отказами.

## Когда не применять

Всё выполняется локально быстро; нет риска каскадного отказа; простой deadline достаточен.

## Пользовательские сценарии

Пользователь получает своевременный успех либо понятный отказ, уже выполненный эффект не дублируется.

## Инварианты

Deadline ограничивает ожидание; повтор только после временной ошибки; breaker прекращает бесполезные вызовы; unknown effect requires reconciliation.

## Архитектурная схема

Client deadline; bounded retry policy; optional breaker, health and metrics.

## Данные и состояния

Closed/open/half-open для breaker; timeout/terminal/unknown outcome.

## Failure paths

Лавина retries, stuck half-open, сетевой timeout после commit.

## Security

Timeout не разрешает обход проверки прав; fallback не раскрывает stale private content.

## Privacy

В ошибках не выводить секреты или payload.

## Наблюдаемость

Timeout rate, breaker transitions, latency и recovery.

## Accessibility

Чёткое состояние, без вечного spinner.

## Варианты реализации

Простой timeout+ограниченный retry; breaker только если наблюдается persistent failure.

## Trade-offs

Breaker ускоряет отказ, но увеличивает состояния/пороговые настройки.

## Anti-patterns

Универсальный бесконечный retry; считать timeout отсутствием эффекта.

## Декомпозиция задач

- Зафиксировать применимость и решение: dependency_deadline_and_failure_defined.
- Выбрать минимальный вариант: Простой timeout+ограниченный retry; breaker только если наблюдается persistent failure.
- Проверить положительный исход и отказ: Синтетический временный сбой восстанавливается в deadline, persistent failure ограничивает вызовы. / Постоянный отказ и неизвестный эффект не ведут к бесконечным/дублирующим действиям.

## Проверки

- Синтетический временный сбой восстанавливается в deadline, persistent failure ограничивает вызовы.
- Постоянный отказ и неизвестный эффект не ведут к бесконечным/дублирующим действиям.
- Conditional · Если breaker нужен, проверить half-open и bounded probes.

## Evidence expectations

- Версия и наблюдаемый исход: Синтетический временный сбой восстанавливается в deadline, persistent failure ограничивает вызовы.
- Отрицательный контроль: Постоянный отказ и неизвестный эффект не ведут к бесконечным/дублирующим действиям.
- Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение.

## Связанные паттерны

- SOL-CROSS-RETRY
- SOL-CROSS-IDEMPOTENCY
- SOL-CROSS-OBSERVABILITY

## Источники

- REF_CLOUD_PATTERNS
- REF_BREAKER
