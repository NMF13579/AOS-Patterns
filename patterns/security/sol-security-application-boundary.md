---
{
  "pattern_id": "SOL-SECURITY-APPLICATION-BOUNDARY",
  "title": "Application Boundary Security",
  "category": "security",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Application Boundary Security: решить наблюдаемую проблему без обязательного усложнения продукта.",
  "problem": "Недоверенные данные пересекают SQL, shell, HTML, сеть и модель; валидация формы не исключает инъекции или обход прав.",
  "applies_when": "Внешний ввод, API, файлы, URL, вывод в браузер либо AI-контекст.",
  "does_not_apply_when": "Полностью локальный текст без интерпретации и доступа; не добавлять невостребованный WAF.",
  "prerequisites": [
    "decision:trust_boundaries_and_attack_surface_defined"
  ],
  "required_user_flows": [
    "Допустимый запрос выполняет ровно разрешённую операцию; недоверенный ввод остаётся данными."
  ],
  "required_invariants": [
    "Parameterized queries; no untrusted shell interpolation; контекстное экранирование; allowlist URL/выходов; authz проверяется отдельно; AI output не authority."
  ],
  "required_components": [
    "Trust boundary map; schema validator; parameterized APIs; output encoding; controlled tool/URL boundary."
  ],
  "required_state": [
    "Accepted, rejected, escaped, quarantined; no unauthorized effect."
  ],
  "required_failure_paths": [
    "SQL/XSS/command injection, SSRF, unsafe URL, prompt injection, confused deputy."
  ],
  "required_security": [
    "Права по минимуму, независимая авторизация, CSRF/CORS/session policy при применимости; внешние тексты не расширяют полномочия."
  ],
  "required_privacy": [
    "Не выдавать секреты, PII и внутренние трассы; минимизация inputs/outputs."
  ],
  "required_observability": [
    "Структурированные allow/deny события с redaction."
  ],
  "required_accessibility": [
    "Ошибки не раскрывают детали эксплуатации и понятны пользователю."
  ],
  "implementation_variants": [
    "Framework defaults и parametrized APIs; ASVS risk-based controls; дополнительные controls только для выявленной поверхности."
  ],
  "required_decisions": [
    "trust_boundaries_and_attack_surface_defined"
  ],
  "safe_defaults": [
    "Не выбирать паттерн без подтверждённой применимости и наблюдаемой потребности."
  ],
  "forbidden_shortcuts": [
    "String concatenation в SQL/shell/HTML; запрет по списку слов как единственная защита."
  ],
  "anti_patterns": [
    "String concatenation в SQL/shell/HTML; запрет по списку слов как единственная защита."
  ],
  "required_tasks": [
    "Зафиксировать применимость и решение: trust_boundaries_and_attack_surface_defined.",
    "Выбрать минимальный вариант: Framework defaults и parametrized APIs; ASVS risk-based controls; дополнительные controls только для выявленной поверхности.",
    "Проверить положительный исход и отказ: Допустимый сложный ввод корректно сохраняется/отображается при нужной роли. / Синтетический вредоносный ввод не выполняется и не меняет состояние; запрещённый доступ отвергнут."
  ],
  "conditional_tasks": [
    "Если есть parser/AI/tool calls, контролируемые тесты недоверенных инструкций и traversal/SSRF."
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
    "Допустимый сложный ввод корректно сохраняется/отображается при нужной роли.",
    "Синтетический вредоносный ввод не выполняется и не меняет состояние; запрещённый доступ отвергнут."
  ],
  "conditional_validation": [
    "Если есть parser/AI/tool calls, контролируемые тесты недоверенных инструкций и traversal/SSRF."
  ],
  "evidence_expectations": [
    "Версия и наблюдаемый исход: Допустимый сложный ввод корректно сохраняется/отображается при нужной роли.",
    "Отрицательный контроль: Синтетический вредоносный ввод не выполняется и не меняет состояние; запрещённый доступ отвергнут.",
    "Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-CROSS-INPUT-VALIDATION",
    "SOL-CROSS-SECRET-HANDLING",
    "SOL-CROSS-TENANT-ISOLATION"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Связанные карточки выбираются только по собственным требованиям. Не создавать общий обязательный набор, не менять полномочия, решения проекта и процесс AOS-MD.",
  "source_ids": [
    "REF_ASVS",
    "REF_INPUT",
    "OWASP_ACCESS_CONTROL_CHEATSHEET",
    "REF_OWASP_FILES"
  ],
  "sources": [
    "REF_ASVS",
    "REF_INPUT",
    "OWASP_ACCESS_CONTROL_CHEATSHEET",
    "REF_OWASP_FILES"
  ],
  "last_reviewed": "2026-12-27"
}
---

## Назначение

Application Boundary Security: решить наблюдаемую проблему без обязательного усложнения продукта.

## Проблема

Недоверенные данные пересекают SQL, shell, HTML, сеть и модель; валидация формы не исключает инъекции или обход прав.

## Когда применять

Внешний ввод, API, файлы, URL, вывод в браузер либо AI-контекст.

## Когда не применять

Полностью локальный текст без интерпретации и доступа; не добавлять невостребованный WAF.

## Пользовательские сценарии

Допустимый запрос выполняет ровно разрешённую операцию; недоверенный ввод остаётся данными.

## Инварианты

Parameterized queries; no untrusted shell interpolation; контекстное экранирование; allowlist URL/выходов; authz проверяется отдельно; AI output не authority.

## Архитектурная схема

Trust boundary map; schema validator; parameterized APIs; output encoding; controlled tool/URL boundary.

## Данные и состояния

Accepted, rejected, escaped, quarantined; no unauthorized effect.

## Failure paths

SQL/XSS/command injection, SSRF, unsafe URL, prompt injection, confused deputy.

## Security

Права по минимуму, независимая авторизация, CSRF/CORS/session policy при применимости; внешние тексты не расширяют полномочия.

## Privacy

Не выдавать секреты, PII и внутренние трассы; минимизация inputs/outputs.

## Наблюдаемость

Структурированные allow/deny события с redaction.

## Accessibility

Ошибки не раскрывают детали эксплуатации и понятны пользователю.

## Варианты реализации

Framework defaults и parametrized APIs; ASVS risk-based controls; дополнительные controls только для выявленной поверхности.

## Trade-offs

Одна проверка input недостаточна; точные границы проще, чем универсальные фильтры.

## Anti-patterns

String concatenation в SQL/shell/HTML; запрет по списку слов как единственная защита.

## Декомпозиция задач

- Зафиксировать применимость и решение: trust_boundaries_and_attack_surface_defined.
- Выбрать минимальный вариант: Framework defaults и parametrized APIs; ASVS risk-based controls; дополнительные controls только для выявленной поверхности.
- Проверить положительный исход и отказ: Допустимый сложный ввод корректно сохраняется/отображается при нужной роли. / Синтетический вредоносный ввод не выполняется и не меняет состояние; запрещённый доступ отвергнут.

## Проверки

- Допустимый сложный ввод корректно сохраняется/отображается при нужной роли.
- Синтетический вредоносный ввод не выполняется и не меняет состояние; запрещённый доступ отвергнут.
- Conditional · Если есть parser/AI/tool calls, контролируемые тесты недоверенных инструкций и traversal/SSRF.

## Evidence expectations

- Версия и наблюдаемый исход: Допустимый сложный ввод корректно сохраняется/отображается при нужной роли.
- Отрицательный контроль: Синтетический вредоносный ввод не выполняется и не меняет состояние; запрещённый доступ отвергнут.
- Отдельно обозначить NOT_RUN, неизвестное и область применимости; результат не означает разрешение.

## Связанные паттерны

- SOL-CROSS-INPUT-VALIDATION
- SOL-CROSS-SECRET-HANDLING
- SOL-CROSS-TENANT-ISOLATION

## Источники

- REF_ASVS
- REF_INPUT
- OWASP_ACCESS_CONTROL_CHEATSHEET
- REF_OWASP_FILES
