# REPOSITORY_SCOPE_AND_CONTENT_POLICY

- `document_id`: `AOS-SP-REPOSITORY-SCOPE`
- `document_version`: `2`
- `repository`: `NMF13579/AOS-Patterns`
- `status`: `DRAFT`
- `purpose`: `repository_scope_and_content_policy`

## Core rule

**AOS-MD направляет процесс, проект владеет требованиями и решениями.**

**AOS-Patterns рекомендует.**

Этот репозиторий остаётся внешней advisory-библиотекой. Он может повышать полноту, качество и надёжность проектных решений, но не получает authority над проектом, человеком, агентом, execution flow или lifecycle.

## Repository boundary

`AOS-Patterns` может содержать:

- Solution Patterns;
- registry metadata;
- schemas;
- fixtures;
- deterministic review and selection engines;
- non-authoritative integration templates;
- provenance и validator contracts;
- advisory UX knowledge;
- documentation и authoring guides, описывающие библиотечный контракт;
- external advisory methodology packs and reference digests (for example, FPF).
- operational knowledge packs that help an agent explain deployment, monitoring, recovery, and incident workflows in plain language.

`AOS-Patterns` не может содержать как authoritative logic:

- approval;
- Risk Profile assignment;
- lifecycle control;
- agent routing;
- model routing;
- task graph authority;
- execution authority;
- commit/push/merge/release authorization;
- automatic project mutation;
- code generation pipeline;
- canonical project Source of Truth.

## Governing-system boundary

`AOS-MD` задаёт процесс разработки; исходные требования, риски, данные, проверки и решения принадлежат принимающему проекту и человеку. Библиотека только консультирует. Исторический AOS-FARM — референс, не активный управляющий слой.

Отсутствие, повреждение или несовместимость `AOS-Patterns` не должны лишать `AOS-MD` способности:

- собирать и уточнять требования;
- создавать specification и task graph;
- управлять scope и lifecycle;
- назначать или запрашивать Risk Profile;
- выполнять human checkpoints;
- принимать approval decisions;
- запускать documentation/code assembly pipelines;
- управлять runtime, evidence и validation;
- контролировать commit, push, merge и release;
- возвращать `BLOCKED` или `UNKNOWN_BLOCKED`.

Библиотека может повышать качество решений, но не должна превращаться в обязательный управляющий компонент.

## Selection and review engine boundary

Deterministic engines внутри репозитория могут:

- принимать только structured input;
- искать подходящие паттерны и зависимости;
- строить advisory reports;
- фиксировать local statuses и exit codes;
- выдавать human-review prompts без authority claims.

Они не могут:

- выбирать следующую задачу в проекте;
- выдавать approval;
- авторизовывать execution;
- менять lifecycle;
- назначать Risk Profile;
- мутировать project files;
- подменять human decision.

Если authority fields присутствуют в report contract, они должны оставаться явным `false`.

## UX Completeness and Recommendation Library boundary

UX-библиотека является **advisory-only**.

Она может:

- принимать структурированный `Project UX Skeleton` как review request;
- проверять полноту относительно UX archetypes, flows, states, element obligations, accessibility checks и failure paths;
- связывать Solution Patterns с UX recommendations;
- возвращать детерминированный advisory report;
- помечать пробелы как `required`, `conditional`, `recommended`, `optional` или `possible_conflict` внутри библиотечного контракта.

Она не может:

- владеть `Project UX Skeleton`;
- изменять `Project UX Skeleton`;
- менять Source of Truth проекта;
- управлять человеком или агентом;
- выдавать approval;
- назначать Risk Profile;
- менять lifecycle;
- выбирать следующую задачу;
- запускать code generation;
- выбирать визуальный стиль;
- автоматически принимать собственные suggestions.

Project UX Skeleton принадлежит принимающему проекту.
Библиотечное предложение не является решением проекта.
Итоговое решение принимает человек в процессе принимающего проекта.

## Validator obligations

Boundary, если он важен, должен быть проверяемым.

Минимум validator обязан проверять:

- required repository files и references;
- отсутствие authority claims в patterns, fixtures и reports;
- deterministic fixture contracts;
- duplicate ID detection;
- provenance presence;
- path-safety restrictions для loaders/CLIs;
- consistency между registry, examples, fixtures и docs.

## Compatibility note

Файл `docs/repository-scope-and-content-policy.md` разрешён только как compatibility pointer на этот canonical document. Он не должен содержать второй нормативный policy body.

