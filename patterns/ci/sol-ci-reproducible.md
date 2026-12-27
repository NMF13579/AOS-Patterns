---
{
  "pattern_id": "SOL-CI-REPRODUCIBLE",
  "title": "Reproducible Build & CI",
  "category": "ci",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Reproducible Build & CI: решить наблюдаемую проблему без обязательного усложнения продукта.",
  "problem": "На другом компьютере сборка отличается; suite случайно пропускает тесты или не проверяет итоговую версию.",
  "applies_when": "Репозиторий выпускает версионируемый артефакт с зависимостями и автоматическими тестами.",
  "does_not_apply_when": "Только текстовый репозиторий: достаточно форматных/ссылочных checks, не заводить инфраструктуру.",
  "prerequisites": [
    "decision:build_environment_and_checks_defined"
  ],
  "required_user_flows": [
    "Сборка чистого checkout проверяется до интеграции; релизный артефакт связан с точным commit."
  ],
  "required_invariants": [
    "Lockfiles и версия runtime; чистое окружение, явно объявленные secrets; checks на точном merge candidate; числа discovered/run; инфраструктурный сбой не PASS."
  ],
  "required_components": [
    "Build script; локальные и/или cloud runners; lint/type/build/test; artifact manifest."
  ],
  "required_state": [
    "Queued, running, PASS, FAIL, BLOCKED, NOT_RUN."
  ],
  "required_failure_paths": [
    "Сеть/runner недоступна, stale cache, tests исчезли, dirty build."
  ],
  "required_security": [
    "Непривилегированные тесты, секреты и production credentials не доступны непроверенному коду."
  ],
  "required_privacy": [
    "Не сохранять персональные данные в build artifacts/logs."
  ],
  "required_observability": [
    "Версия, SHA, job counts, timings, log link, skipped reasons."
  ],
  "required_accessibility": [
    "UI smoke при изменённой пользовательской поверхности."
  ],
  "implementation_variants": [
    "Быстрый локальный CI; полный параллельный CI по риску; один reusable script."
  ],
  "required_decisions": [
    "build_environment_and_checks_defined"
  ],
  "safe_defaults": [
    "Не выбирать паттерн без подтверждённой применимости и наблюдаемой потребности."
  ],
  "forbidden_shortcuts": [
    "Вручную объявлять suite PASS без запуска, менять тест под ошибку, dependency cache как источник истины."
  ],
  "anti_patterns": [
    "Вручную объявлять suite PASS без запуска, менять тест под ошибку, dependency cache как источник истины."
  ],
  "required_tasks": [
    "Зафиксировать применимость и решение: build_environment_and_checks_defined.",
    "Выбрать минимальный вариант: Быстрый локальный CI; полный параллельный CI по риску; один reusable script.",
    "Проверить положительный исход и отказ: Чистая сборка и проверки исполняются для точной версии; видны числа тестов. / Преднамеренно сломанный тест и missing dependency дают FAIL/BLOCKED, не ложный PASS."
  ],
  "conditional_tasks": [
    "При переносе папок сравнить discovery и содержимое артефакта."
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
    "Чистая сборка и проверки исполняются для точной версии; видны числа тестов.",
    "Преднамеренно сломанный тест и missing dependency дают FAIL/BLOCKED, не ложный PASS."
  ],
  "conditional_validation": [
    "При переносе папок сравнить discovery и содержимое артефакта."
  ],
  "evidence_expectations": [
    "Версия и наблюдаемый исход: Чистая сборка и проверки исполняются для точной версии; видны числа тестов.",
    "Отрицательный контроль: Преднамеренно сломанный тест и missing dependency дают FAIL/BLOCKED, не ложный PASS.",
    "Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-TEST-STRATEGY",
    "SOL-CI-RELEASE-ROLLBACK",
    "SOL-CROSS-SECRET-HANDLING"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Связанные карточки выбираются только по собственным требованиям. Не создавать общий обязательный набор, не менять полномочия, решения проекта и процесс AOS-MD.",
  "source_ids": [
    "REF_DORA_CI",
    "REF_DORA_DEPLOY",
    "REF_PLANCI"
  ],
  "sources": [
    "REF_DORA_CI",
    "REF_DORA_DEPLOY",
    "REF_PLANCI"
  ],
  "last_reviewed": "2026-12-27"
}
---

## Назначение

Reproducible Build & CI: решить наблюдаемую проблему без обязательного усложнения продукта.

## Проблема

На другом компьютере сборка отличается; suite случайно пропускает тесты или не проверяет итоговую версию.

## Когда применять

Репозиторий выпускает версионируемый артефакт с зависимостями и автоматическими тестами.

## Когда не применять

Только текстовый репозиторий: достаточно форматных/ссылочных checks, не заводить инфраструктуру.

## Пользовательские сценарии

Сборка чистого checkout проверяется до интеграции; релизный артефакт связан с точным commit.

## Инварианты

Lockfiles и версия runtime; чистое окружение, явно объявленные secrets; checks на точном merge candidate; числа discovered/run; инфраструктурный сбой не PASS.

## Архитектурная схема

Build script; локальные и/или cloud runners; lint/type/build/test; artifact manifest.

## Данные и состояния

Queued, running, PASS, FAIL, BLOCKED, NOT_RUN.

## Failure paths

Сеть/runner недоступна, stale cache, tests исчезли, dirty build.

## Security

Непривилегированные тесты, секреты и production credentials не доступны непроверенному коду.

## Privacy

Не сохранять персональные данные в build artifacts/logs.

## Наблюдаемость

Версия, SHA, job counts, timings, log link, skipped reasons.

## Accessibility

UI smoke при изменённой пользовательской поверхности.

## Варианты реализации

Быстрый локальный CI; полный параллельный CI по риску; один reusable script.

## Trade-offs

Параллельность экономит время, не обязательно ресурсы. Повторяемость важнее количества jobs.

## Anti-patterns

Вручную объявлять suite PASS без запуска, менять тест под ошибку, dependency cache как источник истины.

## Декомпозиция задач

- Зафиксировать применимость и решение: build_environment_and_checks_defined.
- Выбрать минимальный вариант: Быстрый локальный CI; полный параллельный CI по риску; один reusable script.
- Проверить положительный исход и отказ: Чистая сборка и проверки исполняются для точной версии; видны числа тестов. / Преднамеренно сломанный тест и missing dependency дают FAIL/BLOCKED, не ложный PASS.

## Проверки

- Чистая сборка и проверки исполняются для точной версии; видны числа тестов.
- Преднамеренно сломанный тест и missing dependency дают FAIL/BLOCKED, не ложный PASS.
- Conditional · При переносе папок сравнить discovery и содержимое артефакта.

## Evidence expectations

- Версия и наблюдаемый исход: Чистая сборка и проверки исполняются для точной версии; видны числа тестов.
- Отрицательный контроль: Преднамеренно сломанный тест и missing dependency дают FAIL/BLOCKED, не ложный PASS.
- Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение.

## Связанные паттерны

- SOL-TEST-STRATEGY
- SOL-CI-RELEASE-ROLLBACK
- SOL-CROSS-SECRET-HANDLING

## Источники

- REF_DORA_CI
- REF_DORA_DEPLOY
- REF_PLANCI
