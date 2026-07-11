# Selection Rules

Это правила для deterministic Pattern Selection and Composition Engine.

## Поток

`Specification -> structured selection request -> deterministic selection -> composition validation -> selection report`

## Что считается input

Только structured request:
- `request_id`
- `schema_version`
- `capabilities`
- `requirements`
- optional: `constraints`, `explicit_decisions`, `unknowns`, `excluded_patterns`, `preferred_patterns`

## Что делает engine

- валидирует contract;
- сопоставляет capabilities;
- выбирает primary patterns;
- раскрывает required patterns;
- проверяет prerequisites;
- проверяет incompatibilities;
- собирает unresolved decisions;
- строит coverage matrix.

## Что engine не делает

- не читает свободный текст как authority;
- не назначает Risk Profile;
- не расширяет scope Specification;
- не заменяет human review;
- не авторизует execution.

## Deterministic behaviour

Одинаковые входные данные + одинаковая версия библиотеки -> одинаковый report.

## Human review

Если выбор неоднозначен, архитектурно конфликтен или требует product/security decision, engine возвращает `HUMAN_REVIEW_REQUIRED`.

## Provenance

A structured request may optionally carry provenance that points back to the originating Specification and requirement IDs. The Engine validates the structured provenance fields but does not read the referenced Specification file. Missing provenance remains allowed for standalone library use and is surfaced as a review decision for AOS-FARM consumption.
