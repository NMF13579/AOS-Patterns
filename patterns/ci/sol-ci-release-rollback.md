---
{
  "pattern_id": "SOL-CI-RELEASE-ROLLBACK",
  "title": "Safe Release & Rollback",
  "category": "ci",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Safe Release & Rollback: решить наблюдаемую проблему без обязательного усложнения продукта.",
  "problem": "Деплой считают релизом, хотя пользователи не получили версию; откат кода не откатывает схему или данные.",
  "applies_when": "Есть production или тестовая среда, которую необходимо безопасно обновлять.",
  "does_not_apply_when": "Локальный прототип без развёртывания; не вводить обязательную релизную инфраструктуру.",
  "prerequisites": [
    "decision:release_verification_and_recovery_defined"
  ],
  "required_user_flows": [
    "Пользователь получает проверенную версию; при проблеме установлен понятный путь восстановления."
  ],
  "required_invariants": [
    "Версионированный artifact; однозначные target и checks; признаки health и сценарии; DB migration совместимость; rollback/forward fix rehearsal; не выдавать результат за approval."
  ],
  "required_components": [
    "Manifest, migration plan, release notes, smoke checks, recovery runbook."
  ],
  "required_state": [
    "Candidate, verified, deployed, post-check, failed, rolled back."
  ],
  "required_failure_paths": [
    "Половинчатый релиз, новый frontend против старого API, необратимая миграция, ошибочный target."
  ],
  "required_security": [
    "Проверить окружение и разрешение до реального изменения; нет автоматической авторизации из карточки."
  ],
  "required_privacy": [
    "Без PII в release notes/logs; резерв защищён."
  ],
  "required_observability": [
    "SHA, время, smoke result, version endpoint, alerts."
  ],
  "required_accessibility": [
    "Ключевые сценарии/статус во время недоступности; новый UI на телефоне при необходимости."
  ],
  "implementation_variants": [
    "Обычный deploy + checked rollback; feature flag/canary при измеренном риске."
  ],
  "required_decisions": [
    "release_verification_and_recovery_defined"
  ],
  "safe_defaults": [
    "Не выбирать паттерн без подтверждённой применимости и наблюдаемой потребности."
  ],
  "forbidden_shortcuts": [
    "Автопубликация после зелёных тестов без разрешения; откат без проверки базы."
  ],
  "anti_patterns": [
    "Автопубликация после зелёных тестов без разрешения; откат без проверки базы."
  ],
  "required_tasks": [
    "Зафиксировать применимость и решение: release_verification_and_recovery_defined.",
    "Выбрать минимальный вариант: Обычный deploy + checked rollback; feature flag/canary при измеренном риске.",
    "Проверить положительный исход и отказ: На изолированной среде новая версия проходит smoke и безопасный восстановительный сценарий. / Несовместимая миграция/неправильный target не считаются готовностью к релизу."
  ],
  "conditional_tasks": [
    "При реальном релизе отдельное разрешение и post-release проверка доступности."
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
    "На изолированной среде новая версия проходит smoke и безопасный восстановительный сценарий.",
    "Несовместимая миграция/неправильный target не считаются готовностью к релизу."
  ],
  "conditional_validation": [
    "При реальном релизе отдельное разрешение и post-release проверка доступности."
  ],
  "evidence_expectations": [
    "Версия и наблюдаемый исход: На изолированной среде новая версия проходит smoke и безопасный восстановительный сценарий.",
    "Отрицательный контроль: Несовместимая миграция/неправильный target не считаются готовностью к релизу.",
    "Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-DATA-MIGRATION-COMPATIBILITY",
    "SOL-DATA-BACKUP-RESTORE",
    "SOL-CI-REPRODUCIBLE"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Связанные карточки выбираются только по собственным требованиям. Не создавать общий обязательный набор, не менять полномочия, решения проекта и процесс AOS-MD.",
  "source_ids": [
    "REF_DORA_DEPLOY",
    "REF_DORA_DB",
    "REF_PGDUMP"
  ],
  "sources": [
    "REF_DORA_DEPLOY",
    "REF_DORA_DB",
    "REF_PGDUMP"
  ],
  "last_reviewed": "2026-12-27"
}
---

## Назначение

Safe Release & Rollback: решить наблюдаемую проблему без обязательного усложнения продукта.

## Проблема

Деплой считают релизом, хотя пользователи не получили версию; откат кода не откатывает схему или данные.

## Когда применять

Есть production или тестовая среда, которую необходимо безопасно обновлять.

## Когда не применять

Локальный прототип без развёртывания; не вводить обязательную релизную инфраструктуру.

## Пользовательские сценарии

Пользователь получает проверенную версию; при проблеме установлен понятный путь восстановления.

## Инварианты

Версионированный artifact; однозначные target и checks; признаки health и сценарии; DB migration совместимость; rollback/forward fix rehearsal; не выдавать результат за approval.

## Архитектурная схема

Manifest, migration plan, release notes, smoke checks, recovery runbook.

## Данные и состояния

Candidate, verified, deployed, post-check, failed, rolled back.

## Failure paths

Половинчатый релиз, новый frontend против старого API, необратимая миграция, ошибочный target.

## Security

Проверить окружение и разрешение до реального изменения; нет автоматической авторизации из карточки.

## Privacy

Без PII в release notes/logs; резерв защищён.

## Наблюдаемость

SHA, время, smoke result, version endpoint, alerts.

## Accessibility

Ключевые сценарии/статус во время недоступности; новый UI на телефоне при необходимости.

## Варианты реализации

Обычный deploy + checked rollback; feature flag/canary при измеренном риске.

## Trade-offs

Rollback кода не восстанавливает данные; иногда нужен forward repair, который надо заранее описать.

## Anti-patterns

Автопубликация после зелёных тестов без разрешения; откат без проверки базы.

## Декомпозиция задач

- Зафиксировать применимость и решение: release_verification_and_recovery_defined.
- Выбрать минимальный вариант: Обычный deploy + checked rollback; feature flag/canary при измеренном риске.
- Проверить положительный исход и отказ: На изолированной среде новая версия проходит smoke и безопасный восстановительный сценарий. / Несовместимая миграция/неправильный target не считаются готовностью к релизу.

## Проверки

- На изолированной среде новая версия проходит smoke и безопасный восстановительный сценарий.
- Несовместимая миграция/неправильный target не считаются готовностью к релизу.
- Conditional · При реальном релизе отдельное разрешение и post-release проверка доступности.

## Evidence expectations

- Версия и наблюдаемый исход: На изолированной среде новая версия проходит smoke и безопасный восстановительный сценарий.
- Отрицательный контроль: Несовместимая миграция/неправильный target не считаются готовностью к релизу.
- Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение.

## Связанные паттерны

- SOL-DATA-MIGRATION-COMPATIBILITY
- SOL-DATA-BACKUP-RESTORE
- SOL-CI-REPRODUCIBLE

## Источники

- REF_DORA_DEPLOY
- REF_DORA_DB
- REF_PGDUMP
