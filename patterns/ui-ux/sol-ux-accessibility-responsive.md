---
{
  "pattern_id": "SOL-UX-ACCESSIBILITY-RESPONSIVE",
  "title": "Accessibility & Responsive Testing",
  "category": "ui-ux",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Accessibility & Responsive Testing: решить наблюдаемую проблему без обязательного усложнения продукта.",
  "problem": "Интерфейс работает в desktop тесте, но недоступен с клавиатуры или ломается на узком экране.",
  "applies_when": "Новый или изменённый интерактивный UI, формы, диалоги, мобильные сценарии.",
  "does_not_apply_when": "Изменение без UI; не запускать полную матрицу для неизменённого компонента.",
  "prerequisites": [
    "decision:target_devices_states_and_a11y_defined"
  ],
  "required_user_flows": [
    "Пользователь на целевом viewport проходит сценарий и получает явную обратную связь."
  ],
  "required_invariants": [
    "Проверки reflow/overflow, контраст, доступные имена, keyboard/focus, ошибки и touch target; axe выявляет только автоматизируемые нарушения; физическое устройство/assistive test отдельно."
  ],
  "required_components": [
    "Playwright device matrix, axe, DOM geometry, keyboard actions, human/device checks where needed."
  ],
  "required_state": [
    "Loading, empty, error, success, permissions, offline; PASS/FAIL/NOT_RUN by check."
  ],
  "required_failure_paths": [
    "Horizontal scroll, modal focus trap, скрытая кнопка, color-only, устаревший viewport."
  ],
  "required_security": [
    "Права и данные одинаковы на viewport; не открывать элементы через responsive-only bypass."
  ],
  "required_privacy": [
    "Синтетические accounts и fixtures, не передавать screen PII."
  ],
  "required_observability": [
    "Измерять ширину, viewport, axe violations, keyboard/focus results и точный state."
  ],
  "required_accessibility": [
    "Доступные подписи, touch controls и видимый focus; сохранить смысл текста при увеличении."
  ],
  "implementation_variants": [
    "Проверки 320/390/768/1280 px по применимости и browser emulation; физическое устройство/assistive test для сомнительных сценариев."
  ],
  "required_decisions": [
    "target_devices_states_and_a11y_defined"
  ],
  "safe_defaults": [
    "Не выбирать паттерн без подтверждённой применимости и наблюдаемой потребности."
  ],
  "forbidden_shortcuts": [
    "Ноль axe violations объявить полной доступностью; проверять только desktop."
  ],
  "anti_patterns": [
    "Ноль axe violations объявить полной доступностью; проверять только desktop."
  ],
  "required_tasks": [
    "Зафиксировать применимость и решение: target_devices_states_and_a11y_defined.",
    "Выбрать минимальный вариант: Проверки 320/390/768/1280 px по применимости и browser emulation; физическое устройство/assistive test для сомнительных сценариев.",
    "Проверить положительный исход и отказ: На узком viewport и клавиатурой целевой сценарий доступен, ошибки понятны. / Намеренно отсутствующая label, overflow, скрытый CTA либо keyboard focus regression обнаруживаются."
  ],
  "conditional_tasks": [
    "При критичных mobile/PWA/assistive сценариях проверить на реальном устройстве, иначе NOT_RUN."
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
    "На узком viewport и клавиатурой целевой сценарий доступен, ошибки понятны.",
    "Намеренно отсутствующая label, overflow, скрытый CTA либо keyboard focus regression обнаруживаются."
  ],
  "conditional_validation": [
    "При критичных mobile/PWA/assistive сценариях проверить на реальном устройстве, иначе NOT_RUN."
  ],
  "evidence_expectations": [
    "Версия и наблюдаемый исход: На узком viewport и клавиатурой целевой сценарий доступен, ошибки понятны.",
    "Отрицательный контроль: Намеренно отсутствующая label, overflow, скрытый CTA либо keyboard focus regression обнаруживаются.",
    "Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-UX-VISUAL-REGRESSION",
    "SOL-UX-HUMAN-ACCEPTANCE"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Связанные карточки выбираются только по собственным требованиям. Не создавать общий обязательный набор, не менять полномочия, решения проекта и процесс AOS-MD.",
  "source_ids": [
    "REF_PW_A11Y",
    "REF_PW_EMULATION",
    "REF_WAI_TOOLS"
  ],
  "sources": [
    "REF_PW_A11Y",
    "REF_PW_EMULATION",
    "REF_WAI_TOOLS"
  ],
  "last_reviewed": "2026-12-27"
}
---

## Назначение

Accessibility & Responsive Testing: решить наблюдаемую проблему без обязательного усложнения продукта.

## Проблема

Интерфейс работает в desktop тесте, но недоступен с клавиатуры или ломается на узком экране.

## Когда применять

Новый или изменённый интерактивный UI, формы, диалоги, мобильные сценарии.

## Когда не применять

Изменение без UI; не запускать полную матрицу для неизменённого компонента.

## Пользовательские сценарии

Пользователь на целевом viewport проходит сценарий и получает явную обратную связь.

## Инварианты

Проверки reflow/overflow, контраст, доступные имена, keyboard/focus, ошибки и touch target; axe выявляет только автоматизируемые нарушения; физическое устройство/assistive test отдельно.

## Архитектурная схема

Playwright device matrix, axe, DOM geometry, keyboard actions, human/device checks where needed.

## Данные и состояния

Loading, empty, error, success, permissions, offline; PASS/FAIL/NOT_RUN by check.

## Failure paths

Horizontal scroll, modal focus trap, скрытая кнопка, color-only, устаревший viewport.

## Security

Права и данные одинаковы на viewport; не открывать элементы через responsive-only bypass.

## Privacy

Синтетические accounts и fixtures, не передавать screen PII.

## Наблюдаемость

Измерять ширину, viewport, axe violations, keyboard/focus results и точный state.

## Accessibility

Доступные подписи, touch controls и видимый focus; сохранить смысл текста при увеличении.

## Варианты реализации

Проверки 320/390/768/1280 px по применимости и browser emulation; физическое устройство/assistive test для сомнительных сценариев.

## Trade-offs

axe не покрывает все WCAG и эмуляция не равна реальному iPhone; применять адресно.

## Anti-patterns

Ноль axe violations объявить полной доступностью; проверять только desktop.

## Декомпозиция задач

- Зафиксировать применимость и решение: target_devices_states_and_a11y_defined.
- Выбрать минимальный вариант: Проверки 320/390/768/1280 px по применимости и browser emulation; физическое устройство/assistive test для сомнительных сценариев.
- Проверить положительный исход и отказ: На узком viewport и клавиатурой целевой сценарий доступен, ошибки понятны. / Намеренно отсутствующая label, overflow, скрытый CTA либо keyboard focus regression обнаруживаются.

## Проверки

- На узком viewport и клавиатурой целевой сценарий доступен, ошибки понятны.
- Намеренно отсутствующая label, overflow, скрытый CTA либо keyboard focus regression обнаруживаются.
- Conditional · При критичных mobile/PWA/assistive сценариях проверить на реальном устройстве, иначе NOT_RUN.

## Evidence expectations

- Версия и наблюдаемый исход: На узком viewport и клавиатурой целевой сценарий доступен, ошибки понятны.
- Отрицательный контроль: Намеренно отсутствующая label, overflow, скрытый CTA либо keyboard focus regression обнаруживаются.
- Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение.

## Связанные паттерны

- SOL-UX-VISUAL-REGRESSION
- SOL-UX-HUMAN-ACCEPTANCE

## Источники

- REF_PW_A11Y
- REF_PW_EMULATION
- REF_WAI_TOOLS
