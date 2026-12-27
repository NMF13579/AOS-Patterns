---
{
  "pattern_id": "SOL-TEST-CONTRACT",
  "title": "Consumer / Provider Contract Testing",
  "category": "testing",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Consumer / Provider Contract Testing: решить наблюдаемую проблему без обязательного усложнения продукта.",
  "problem": "Mock клиента не соответствует действительному API; регрессия проявляется после доставки.",
  "applies_when": "Раздельные клиенты/поставщики, внутренние адаптеры и versioned API.",
  "does_not_apply_when": "Одна функция без реальной интеграционной границы; unit достаточно.",
  "prerequisites": [
    "decision:contract_and_consumers_defined"
  ],
  "required_user_flows": [
    "Клиент получает представленный контракт, provider подтверждает те же разрешённые взаимодействия."
  ],
  "required_invariants": [
    "Проверять реальные producer/consumer ожидания; schema плюс семантика, отрицания и права; fixture не равна production."
  ],
  "required_components": [
    "Consumer fixture; provider integration test; контракт с версиями."
  ],
  "required_state": [
    "Согласован, несовместим, unknown provider."
  ],
  "required_failure_paths": [
    "Mock устарел, optional стало required, другой код ошибки, неверная версия."
  ],
  "required_security": [
    "Тесты используют тестовые роли и API, не рабочие secrets; проверка межорганизационных границ."
  ],
  "required_privacy": [
    "Fixtures не содержат production payload, snapshot не раскрывает приватные поля."
  ],
  "required_observability": [
    "Связь версии контракта и результата проверки."
  ],
  "required_accessibility": [
    "При изменении ошибок проверить воспринимаемое сообщение клиентом."
  ],
  "implementation_variants": [
    "OpenAPI diff и provider test; consumer-driven suite при нескольких независимых потребителях."
  ],
  "required_decisions": [
    "contract_and_consumers_defined"
  ],
  "safe_defaults": [
    "Не выбирать паттерн без подтверждённой применимости и наблюдаемой потребности."
  ],
  "forbidden_shortcuts": [
    "Генерировать одинаковые mocks из неверной схемы и считать независимой проверкой."
  ],
  "anti_patterns": [
    "Генерировать одинаковые mocks из неверной схемы и считать независимой проверкой."
  ],
  "required_tasks": [
    "Зафиксировать применимость и решение: contract_and_consumers_defined.",
    "Выбрать минимальный вариант: OpenAPI diff и provider test; consumer-driven suite при нескольких независимых потребителях.",
    "Проверить положительный исход и отказ: Consumer и provider проходят согласованные примеры на текущей версии. / Нарушение обязательного поля, ошибочного статуса или scope ломает проверку."
  ],
  "conditional_tasks": [
    "При нескольких версиях проверить совместимость обещанных версий."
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
    "Consumer и provider проходят согласованные примеры на текущей версии.",
    "Нарушение обязательного поля, ошибочного статуса или scope ломает проверку."
  ],
  "conditional_validation": [
    "При нескольких версиях проверить совместимость обещанных версий."
  ],
  "evidence_expectations": [
    "Версия и наблюдаемый исход: Consumer и provider проходят согласованные примеры на текущей версии.",
    "Отрицательный контроль: Нарушение обязательного поля, ошибочного статуса или scope ломает проверку.",
    "Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-API-CONTRACT-VERSIONING",
    "SOL-TEST-STRATEGY"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Связанные карточки выбираются только по собственным требованиям. Не создавать общий обязательный набор, не менять полномочия, решения проекта и процесс AOS-MD.",
  "source_ids": [
    "REF_TEST_PYRAMID",
    "REF_OPENAPI"
  ],
  "sources": [
    "REF_TEST_PYRAMID",
    "REF_OPENAPI"
  ],
  "last_reviewed": "2026-12-27"
}
---

## Назначение

Consumer / Provider Contract Testing: решить наблюдаемую проблему без обязательного усложнения продукта.

## Проблема

Mock клиента не соответствует действительному API; регрессия проявляется после доставки.

## Когда применять

Раздельные клиенты/поставщики, внутренние адаптеры и versioned API.

## Когда не применять

Одна функция без реальной интеграционной границы; unit достаточно.

## Пользовательские сценарии

Клиент получает представленный контракт, provider подтверждает те же разрешённые взаимодействия.

## Инварианты

Проверять реальные producer/consumer ожидания; schema плюс семантика, отрицания и права; fixture не равна production.

## Архитектурная схема

Consumer fixture; provider integration test; контракт с версиями.

## Данные и состояния

Согласован, несовместим, unknown provider.

## Failure paths

Mock устарел, optional стало required, другой код ошибки, неверная версия.

## Security

Тесты используют тестовые роли и API, не рабочие secrets; проверка межорганизационных границ.

## Privacy

Fixtures не содержат production payload, snapshot не раскрывает приватные поля.

## Наблюдаемость

Связь версии контракта и результата проверки.

## Accessibility

При изменении ошибок проверить воспринимаемое сообщение клиентом.

## Варианты реализации

OpenAPI diff и provider test; consumer-driven suite при нескольких независимых потребителях.

## Trade-offs

Контрактные тесты дешевле полного E2E, но не доказывают весь user journey.

## Anti-patterns

Генерировать одинаковые mocks из неверной схемы и считать независимой проверкой.

## Декомпозиция задач

- Зафиксировать применимость и решение: contract_and_consumers_defined.
- Выбрать минимальный вариант: OpenAPI diff и provider test; consumer-driven suite при нескольких независимых потребителях.
- Проверить положительный исход и отказ: Consumer и provider проходят согласованные примеры на текущей версии. / Нарушение обязательного поля, ошибочного статуса или scope ломает проверку.

## Проверки

- Consumer и provider проходят согласованные примеры на текущей версии.
- Нарушение обязательного поля, ошибочного статуса или scope ломает проверку.
- Conditional · При нескольких версиях проверить совместимость обещанных версий.

## Evidence expectations

- Версия и наблюдаемый исход: Consumer и provider проходят согласованные примеры на текущей версии.
- Отрицательный контроль: Нарушение обязательного поля, ошибочного статуса или scope ломает проверку.
- Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение.

## Связанные паттерны

- SOL-API-CONTRACT-VERSIONING
- SOL-TEST-STRATEGY

## Источники

- REF_TEST_PYRAMID
- REF_OPENAPI
