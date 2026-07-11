# Pattern Selection and Composition Engine

## Что это

Это **deterministic selection layer**, а не agent router и не dispatcher между моделями.

Вход:
- структурированный selection request;
- registry of Solution Patterns;
- локальные schemas и fixtures.

Выход:
- selection report с объяснимым выбором;
- список primary patterns;
- раскрытые required patterns;
- conflicts, missing prerequisites, unresolved decisions;
- предварительная coverage matrix;
- статус selection engine.

## Границы

Engine не делает:
- LLM-вызовы;
- semantic parsing свободного текста;
- embeddings;
- RAG;
- vector DB;
- model routing;
- agent routing;
- commit / push / merge / release;
- approval simulation;
- Risk Profile assignment;
- execution authorization.

## Алгоритм

1. Валидирует request contract.
2. Загружает registry.
3. Deterministic matching по capabilities, triggers, constraints, explicit decisions, preferred/excluded patterns.
4. Выбирает однозначные primary patterns.
5. Раскрывает required_patterns транзитивно.
6. Проверяет prerequisites.
7. Проверяет incompatibilities.
8. Собирает unresolved decisions и validation obligations.
9. Формирует coverage matrix.
10. Возвращает стабильный selection report.

## Exit codes

| Status | Code |
|---|---:|
| `SELECTION_COMPLETE` | 0 |
| `SELECTION_COMPLETE_WITH_DECISIONS` | 10 |
| `NO_MATCH` | 20 |
| `MISSING_PREREQUISITE` | 21 |
| `PATTERN_CONFLICT` | 22 |
| `DEPENDENCY_CYCLE` | 23 |
| `INVALID_REQUEST` | 30 |
| `INVALID_REGISTRY` | 31 |
| `UNSUPPORTED_SCHEMA` | 32 |
| `HUMAN_REVIEW_REQUIRED` | 40 |
| `UNKNOWN_BLOCKED` | 50 |

## Path safety

- `pathlib.Path` и `Path.resolve()` обязательны.
- traversal запрещён.
- symlink traversal запрещён.
- запись вне разрешённых root запрещена.
- temporary outputs — disposable и local-only.

## Why this is not approval

`SELECTION_COMPLETE` означает только, что набор patterns можно структурно собрать без известных conflicts. Это **не** approval, **не** CI pass и **не** execution authority.


## Запуск

```bash
python3 -m pattern_selection.cli --help
python3 -m pattern_selection.cli select \
  --request examples/selection/password-recovery-request.yaml \
  --registry registry.yaml \
  --json
```

Имя package — `pattern_selection`, а не `selectors`: это намеренно, чтобы не скрывать стандартный модуль Python `selectors`.

## Expected negative fixtures

Negative fixture — это проверка ожидаемого отказа, а не дефект библиотеки. Manifest содержит `fixture_id`, `request_path`, `expected_status`, `expected_exit_code`, а при domain refusal также `expected_error_code` и `expected_message_contains`.

Например, пустой request возвращает structured report со значениями:

- `final_status: INVALID_REQUEST`;
- `error_code: EMPTY_REQUEST`;
- `message: empty request`;
- exit code `30`.

Validator считает такой fixture **PASS только при точном совпадении** фактических и ожидаемых status/exit code/diagnostic. Неожиданный статус, неожидаемое принятие invalid input или неструктурированное исключение — validator failure.

## Consumption metadata

Canonical reports now include:

- `provenance_status`;
- `request_provenance` when provided;
- `selected_pattern_maturities`;
- `selection_consumption` guidance.

These fields help a future consumer decide whether only draft planning is safe. They do not create execution authority or router eligibility.


## Repository boundary

The engine is constrained by `docs/repository-scope-and-content-policy.md` (`AOS-SP-REPOSITORY-SCOPE`). It may search, compose, and report on solution patterns, but it may not become an agent router, project controller, lifecycle manager, or approval authority.
