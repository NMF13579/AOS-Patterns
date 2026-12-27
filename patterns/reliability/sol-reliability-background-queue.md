---
{
  "pattern_id": "SOL-RELIABILITY-BACKGROUND-QUEUE",
  "title": "Background Jobs & Queue",
  "category": "reliability",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Background Jobs & Queue: решить наблюдаемую проблему без обязательного усложнения продукта.",
  "problem": "Длительная обработка блокирует UI, теряет работу после перезапуска или выполняет задачу дважды.",
  "applies_when": "Долгая обработка документов/импорта либо неравномерная нагрузка; нужен асинхронный результат.",
  "does_not_apply_when": "Малая быстрая операция выполняется в пределах deadline; не вводить брокер по умолчанию.",
  "prerequisites": [
    "decision:job_state_and_effect_defined"
  ],
  "required_user_flows": [
    "Пользователь получает ID задания, видит прогресс/сбой и может открывать готовый результат."
  ],
  "required_invariants": [
    "Устойчивый статус и payload revision; повторный consumer идемпотентен; доступ проверяется при чтении результата; terminal failures видимы."
  ],
  "required_components": [
    "Job table/worker или broker при измеренной нагрузке; polling/status endpoint; retry budget."
  ],
  "required_state": [
    "Queued/running/succeeded/failed/cancelled/unknown; dead-letter если применимо."
  ],
  "required_failure_paths": [
    "Restart, duplicate delivery, отмена, quota, зависший worker, потерян ответ."
  ],
  "required_security": [
    "Разрешённый actor/scope сохраняется или перепроверяется; недоверенные документы не инструкции; secrets в worker минимальны."
  ],
  "required_privacy": [
    "Хранение только нужного payload и результатов; сроки удаления, tenant scope."
  ],
  "required_observability": [
    "Queue lag, попытки, timeouts, dead letter, correlation ID."
  ],
  "required_accessibility": [
    "Понятный статус, безопасная отмена если технически возможна, нет ложного сообщения об успехе."
  ],
  "implementation_variants": [
    "Простая job table+worker; broker только при доказанном throughput/retry need."
  ],
  "required_decisions": [
    "job_state_and_effect_defined"
  ],
  "safe_defaults": [
    "Не выбирать паттерн без подтверждённой применимости и наблюдаемой потребности."
  ],
  "forbidden_shortcuts": [
    "Запустить background thread без durable state; считать HTTP 202 окончательным успехом."
  ],
  "anti_patterns": [
    "Запустить background thread без durable state; считать HTTP 202 окончательным успехом."
  ],
  "required_tasks": [
    "Зафиксировать применимость и решение: job_state_and_effect_defined.",
    "Выбрать минимальный вариант: Простая job table+worker; broker только при доказанном throughput/retry need.",
    "Проверить положительный исход и отказ: Задание переживает остановку worker; повтор не создаёт второй эффект. / Ошибочный payload, недоступная зависимость и повтор остаются ограниченными и видимыми."
  ],
  "conditional_tasks": [
    "При broker проверить ordering, дубли, dead-letter и отдельный доступ к результату."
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
    "Задание переживает остановку worker; повтор не создаёт второй эффект.",
    "Ошибочный payload, недоступная зависимость и повтор остаются ограниченными и видимыми."
  ],
  "conditional_validation": [
    "При broker проверить ordering, дубли, dead-letter и отдельный доступ к результату."
  ],
  "evidence_expectations": [
    "Версия и наблюдаемый исход: Задание переживает остановку worker; повтор не создаёт второй эффект.",
    "Отрицательный контроль: Ошибочный payload, недоступная зависимость и повтор остаются ограниченными и видимыми.",
    "Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-CROSS-IDEMPOTENCY",
    "SOL-CROSS-RETRY",
    "SOL-CROSS-TENANT-ISOLATION"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Связанные карточки выбираются только по собственным требованиям. Не создавать общий обязательный набор, не менять полномочия, решения проекта и процесс AOS-MD.",
  "source_ids": [
    "REF_ASYNC",
    "REF_QUEUE",
    "REF_CLOUD_PATTERNS"
  ],
  "sources": [
    "REF_ASYNC",
    "REF_QUEUE",
    "REF_CLOUD_PATTERNS"
  ],
  "last_reviewed": "2026-12-27"
}
---

## Назначение

Background Jobs & Queue: решить наблюдаемую проблему без обязательного усложнения продукта.

## Проблема

Длительная обработка блокирует UI, теряет работу после перезапуска или выполняет задачу дважды.

## Когда применять

Долгая обработка документов/импорта либо неравномерная нагрузка; нужен асинхронный результат.

## Когда не применять

Малая быстрая операция выполняется в пределах deadline; не вводить брокер по умолчанию.

## Пользовательские сценарии

Пользователь получает ID задания, видит прогресс/сбой и может открывать готовый результат.

## Инварианты

Устойчивый статус и payload revision; повторный consumer идемпотентен; доступ проверяется при чтении результата; terminal failures видимы.

## Архитектурная схема

Job table/worker или broker при измеренной нагрузке; polling/status endpoint; retry budget.

## Данные и состояния

Queued/running/succeeded/failed/cancelled/unknown; dead-letter если применимо.

## Failure paths

Restart, duplicate delivery, отмена, quota, зависший worker, потерян ответ.

## Security

Разрешённый actor/scope сохраняется или перепроверяется; недоверенные документы не инструкции; secrets в worker минимальны.

## Privacy

Хранение только нужного payload и результатов; сроки удаления, tenant scope.

## Наблюдаемость

Queue lag, попытки, timeouts, dead letter, correlation ID.

## Accessibility

Понятный статус, безопасная отмена если технически возможна, нет ложного сообщения об успехе.

## Варианты реализации

Простая job table+worker; broker только при доказанном throughput/retry need.

## Trade-offs

Устойчивость и async UX ценой очереди, наблюдения, повторов.

## Anti-patterns

Запустить background thread без durable state; считать HTTP 202 окончательным успехом.

## Декомпозиция задач

- Зафиксировать применимость и решение: job_state_and_effect_defined.
- Выбрать минимальный вариант: Простая job table+worker; broker только при доказанном throughput/retry need.
- Проверить положительный исход и отказ: Задание переживает остановку worker; повтор не создаёт второй эффект. / Ошибочный payload, недоступная зависимость и повтор остаются ограниченными и видимыми.

## Проверки

- Задание переживает остановку worker; повтор не создаёт второй эффект.
- Ошибочный payload, недоступная зависимость и повтор остаются ограниченными и видимыми.
- Conditional · При broker проверить ordering, дубли, dead-letter и отдельный доступ к результату.

## Evidence expectations

- Версия и наблюдаемый исход: Задание переживает остановку worker; повтор не создаёт второй эффект.
- Отрицательный контроль: Ошибочный payload, недоступная зависимость и повтор остаются ограниченными и видимыми.
- Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение.

## Связанные паттерны

- SOL-CROSS-IDEMPOTENCY
- SOL-CROSS-RETRY
- SOL-CROSS-TENANT-ISOLATION

## Источники

- REF_ASYNC
- REF_QUEUE
- REF_CLOUD_PATTERNS
