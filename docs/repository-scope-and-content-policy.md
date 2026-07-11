# AOS-Solution-Patterns — границы репозитория и политика содержимого

- `document_id`: `AOS-SP-REPOSITORY-SCOPE`
- `document_version`: `1`
- `status`: `DRAFT`
- `repository`: `NMF13579/AOS-Solution-Patterns`
- `purpose`: `repository_scope_and_content_policy`
- `approval_status`: `not_approved`

## 1. Назначение документа

Этот документ определяет:

- назначение репозитория `AOS-Solution-Patterns`;
- допустимое содержимое репозитория;
- недопустимое содержимое репозитория;
- границу ответственности между `AOS-FARM` и `AOS-Solution-Patterns`;
- правила добавления новых паттернов;
- правила работы механизмов поиска и композиции паттернов;
- границы authority внешней библиотеки;
- правила подключения библиотеки к `AOS-FARM`;
- требования к проверкам, версиям и provenance;
- условия, при которых изменение должно быть заблокировано или передано на human review.

Документ используется:

- агентами, работающими в репозитории;
- людьми, выполняющими review;
- validator-ами репозитория;
- авторами новых паттернов;
- разработчиками будущей интеграции с `AOS-FARM`.

## 2. Основная граница ответственности

Зафиксированная архитектурная граница:

```text
AOS-FARM
→ обязательная система управления агентом и проектом

AOS-Solution-Patterns
→ необязательная внешняя библиотека инженерных знаний
```

`AOS-FARM` должен оставаться полностью работоспособным без подключения `AOS-Solution-Patterns`.

Отсутствие, повреждение или несовместимость внешней библиотеки не должны лишать `AOS-FARM` возможности:

- провести интервью;
- создать Specification;
- выполнить декомпозицию;
- создать task graph;
- управлять scope;
- назначить или запросить Risk Profile;
- выполнять human checkpoints;
- управлять approval;
- управлять lifecycle;
- запускать Documentation Assembly Pipeline;
- запускать Code Assembly Pipeline;
- использовать Assembly Core;
- выполнять validation;
- проверять Evidence;
- управлять runtime;
- контролировать commit, push, merge и release;
- возвращать `BLOCKED` или `UNKNOWN_BLOCKED`.

Внешняя библиотека может улучшать качество, полноту, надёжность и скорость проектирования, но не должна становиться обязательным управляющим компонентом.

## 3. Ответственность AOS-FARM

Только `AOS-FARM` отвечает за управление агентом и проектом.

В `AOS-FARM` должны находиться:

- процесс интервью;
- сбор и уточнение требований;
- создание Specification;
- проверка качества требований;
- создание acceptance criteria;
- декомпозиция;
- task graph;
- выбор следующей задачи;
- управление scope;
- управление контекстом;
- управление моделями и агентами;
- маршрутизация работы;
- Documentation Assembly Pipeline;
- Code Assembly Pipeline;
- Assembly Core;
- Governance Module;
- Control Module;
- Risk Profile;
- human checkpoints;
- approval boundary;
- lifecycle;
- runtime enforcement;
- управление командами;
- управление изменениями файлов;
- protected/canonical boundaries;
- Source of Truth policy;
- Evidence policy;
- readiness checks;
- validators проекта;
- coverage требований, задач и Evidence;
- commit/push/merge/release boundaries;
- destructive operation boundary;
- `UNKNOWN_BLOCKED` handling;
- fail-closed поведение;
- обязательный минимальный уровень безопасности;
- решение о возможности продолжения работы.

Ни один из перечисленных механизмов не должен переноситься в `AOS-Solution-Patterns`.

## 4. Ответственность AOS-Solution-Patterns

`AOS-Solution-Patterns` хранит переиспользуемые инженерные знания о реализации типовых возможностей создаваемых приложений.

Библиотека отвечает на вопрос:

> Какие проверенные свойства, ограничения, зависимости, failure paths и проверки относятся к данной возможности приложения?

Библиотека может содержать:

- Solution Patterns;
- сквозные инженерные паттерны;
- варианты реализации;
- условия применимости и неприменимости;
- prerequisites;
- required/related/incompatible patterns;
- инженерные, security и privacy инварианты;
- failure paths и abuse cases;
- состояния и переходы;
- компоненты и data flows решения;
- варианты отказа;
- требования к observability конкретной функции;
- recommended checks и negative tests;
- version compatibility;
- sources и provenance;
- reference implementations;
- примеры композиции;
- fixtures, schemas и validator самой библиотеки;
- детерминированный механизм поиска и раскрытия зависимостей между паттернами.

## 5. Допустимые категории паттернов

Допустимы доменные и прикладные паттерны, описывающие свойства создаваемой системы, включая:

- идентификацию и доступ;
- сообщения и уведомления;
- интеграции и webhooks;
- данные, retention, export/import, migrations;
- надёжность: idempotency, retry, backoff, dead letter handling, reconciliation, concurrency control;
- платежи;
- файлы;
- поиск, фильтрацию, pagination и защиту от дорогих запросов;
- observability конкретной функции приложения.

## 6. Допустимые сквозные паттерны

В библиотеке разрешены сквозные паттерны, если они описывают свойства создаваемой системы, а не управление агентом:

- `SOL-CROSS-IDEMPOTENCY`
- `SOL-CROSS-RETRY`
- `SOL-CROSS-RATE-LIMITING`
- `SOL-CROSS-AUDIT-LOGGING`
- `SOL-CROSS-SECRET-HANDLING`
- `SOL-CROSS-DATA-RETENTION`
- `SOL-CROSS-TENANT-ISOLATION`
- `SOL-CROSS-INPUT-VALIDATION`
- `SOL-CROSS-OUTPUT-ENCODING`
- `SOL-CROSS-CONCURRENCY-CONTROL`
- `SOL-CROSS-OBSERVABILITY`
- `SOL-CROSS-BACKWARD-COMPATIBILITY`

## 7. Недопустимое содержимое

В `AOS-Solution-Patterns` запрещено размещать управление агентом или проектом.

Запрещены:

- lifecycle management;
- Risk Profile assignment;
- approval logic и human approval simulation;
- human checkpoint orchestration;
- task readiness и task selection authority;
- project scope control;
- protected/canonical control;
- Source of Truth promotion;
- Evidence approval logic;
- commit/push/merge/release/destructive authorization;
- runtime enforcement проекта;
- command/write guard;
- управление памятью, инструментами, model routing, agent routing, subagents;
- управление контекстом проекта, token budget, retry budget, permissions агента;
- Build Step sequencing как управляющая логика;
- Documentation/Code Assembly Pipeline, Assembly Core, Governance Module, Control Module;
- AOS validators, onboarding workflow, approval witness, lifecycle templates;
- копии canonical sources `AOS-FARM`.

## 8. Запрещённые типы паттернов

Не должны добавляться паттерны вида:

- `AGENT-HUMAN-CHECKPOINT`
- `AGENT-TOOL-ALLOWLIST`
- `AGENT-LEAST-PRIVILEGE`
- `AGENT-ACTION-BUDGET`
- `AGENT-MEMORY-WRITE-GATE`
- `AGENT-MODEL-ROUTING`
- `AGENT-TASK-SELECTION`
- `AGENT-SCOPE-CONTROL`
- `AGENT-APPROVAL`
- `AGENT-RISK-PROFILE`
- `AGENT-LIFECYCLE`
- `AGENT-COMMIT-AUTHORIZATION`
- `AGENT-PUSH-AUTHORIZATION`
- `AGENT-RELEASE-AUTHORIZATION`
- `DEV-AOS-TASK-READINESS`
- `DEV-AOS-APPROVAL-BOUNDARY`
- `DEV-AOS-LIFECYCLE`
- `DEV-AOS-EVIDENCE-GATE`
- `DEV-AOS-CONTROL-MODULE`
- `DEV-AOS-RUNTIME-ENFORCEMENT`

Подобные механизмы принадлежат `AOS-FARM`.

## 9. Граница базовых и дополнительных функций

`AOS-FARM` обязан содержать базовые правила, без которых безопасная работа невозможна. Библиотека содержит расширенные инженерные знания.

Пример:

- `AOS-FARM`: не хранить пароль в открытом виде; не считать PASS approval; не выполнять неизвестное действие; требовать scoped task.
- `AOS-Solution-Patterns`: варианты password hashing; password recovery flow; single-use token requirements; account enumeration protection; session revocation variants; negative test catalogue.

Библиотека расширяет инженерное содержание, но не управляет процессом применения этого содержания.

## 10. Роль механизма поиска и композиции

Механизм поиска в библиотеке имеет узкую роль.

Он может:

- принимать structured request;
- искать подходящие паттерны;
- возвращать кандидатов;
- проверять prerequisites;
- раскрывать `required_patterns`;
- находить циклы и несовместимости;
- собирать invariants, failure paths, validation obligations и sources;
- возвращать открытые инженерные вопросы;
- формировать deterministic report.

Он не может:

- управлять агентом или проектом;
- создавать task graph как Source of Truth;
- выбирать следующую task;
- назначать Risk Profile;
- запрашивать или выдавать approval;
- менять lifecycle;
- запускать или останавливать pipeline;
- разрешать execution;
- изменять файлы пользовательского проекта;
- выполнять команды, commit, push, merge или release;
- принимать решения за `AOS-FARM`;
- расширять scope;
- считать собственный PASS разрешением на действие.

Концептуальная роль:

```text
запрос паттернов
→ поиск
→ раскрытие зависимостей
→ проверка совместимости
→ справочный пакет результата
```

## 11. Контракт входа от AOS-FARM

`AOS-FARM` может передавать в библиотеку только structured request. Библиотека не должна самостоятельно читать:

- полный репозиторий пользовательского проекта;
- историю переписки;
- неограниченный контекст;
- секреты;
- project environment variables;
- approval records;
- lifecycle records;
- Evidence;
- protected/canonical files;
- runtime session агента.

Расширение входного контракта требует отдельного review.

## 12. Контракт ответа библиотеки

Библиотека может вернуть:

- matched/required patterns;
- required invariants;
- failure paths;
- validation obligations;
- open engineering questions;
- conflicts;
- missing prerequisites;
- authority block c explicit false values.

Библиотека не должна возвращать:

- `APPROVED`;
- `READY_FOR_EXECUTION`;
- разрешение начать работу;
- разрешение изменить файл;
- разрешение выполнить команду;
- разрешение на commit, push, merge или release;
- назначенный Risk Profile;
- изменённый lifecycle;
- окончательный task graph;
- human approval;
- Source of Truth promotion.

## 13. Source of Truth

`AOS-Solution-Patterns` может быть Source of Truth только для:

- собственного registry;
- собственных pattern files;
- собственных schemas;
- собственных manifests;
- собственной версии библиотеки;
- собственных provenance records;
- собственных fixtures;
- собственного validator contract.

Он не является Source of Truth для:

- Specification пользовательского проекта;
- task graph;
- architecture проекта;
- Evidence;
- approval;
- lifecycle;
- Risk Profile;
- execution authority;
- merge/release decisions;
- protected/canonical файлов проекта;
- архитектуры `AOS-FARM`.

Если библиотечный паттерн конфликтует с утверждённой Specification проекта, `AOS-FARM` должен зафиксировать конфликт и передать его на human review. Библиотека не может самостоятельно переписать Specification.

## 14. Необязательность библиотеки

Подключение библиотеки должно быть необязательным.

При недоступности библиотеки `AOS-FARM` должен:

- продолжить собственный процесс;
- не терять управление агентом и проектом;
- использовать собственный минимальный уровень безопасности;
- зафиксировать отсутствие дополнительного источника знаний;
- при необходимости создать исследовательскую задачу;
- не считать отсутствие библиотеки approval или PASS;
- не подменять отсутствие данных предположением.

Допустимые результаты:

- `library_available: false`, `library_result: NOT_RUN`
- или `library_result: UNKNOWN_BLOCKED`, если библиотека была обязательна для конкретного явно утверждённого требования.

## 15. Правила происхождения материалов

Каждый существенный паттерн должен иметь provenance.

Приоритет источников:

1. официальные стандарты;
2. официальные протоколы;
3. OWASP;
4. NIST;
5. IETF;
6. W3C;
7. официальная документация;
8. peer-reviewed исследования;
9. зрелые reference implementations;
10. curated каталоги.

Популярность репозитория не является доказательством качества.

## 16. Минимальный контракт паттерна

Каждый паттерн должен содержать поля инженерного контракта, а поля управления проектом запрещены.

Запрещённые поля:

- `approval_required`
- `approval_granted`
- `risk_profile`
- `execution_authorized`
- `commit_authorized`
- `push_authorized`
- `release_authorized`
- `lifecycle_transition`
- `next_task`
- `agent_assignment`
- `model_assignment`

Паттерн может указать, что существует инженерное решение, но не должен определять процесс получения approval.

## 17. Инженерные вопросы и human decisions

Библиотека может возвращать открытые инженерные вопросы, например:

- аннулировать ли существующие сессии после смены пароля;
- какой срок действия recovery token;
- разрешены ли несколько активных устройств;
- нужна ли история уведомлений;
- какой retention требуется;
- требуется ли provider failover.

Библиотека не должна:

- решать, кто должен ответить;
- управлять очередью human checkpoints;
- останавливать lifecycle;
- назначать blocking-статус проекта;
- выбирать безопасное продолжение вне собственных данных;
- записывать решение как approval.

## 18. Validators

### 18.1 Validator библиотеки

Validator библиотеки проверяет только:

- структуру репозитория;
- registry;
- schemas;
- уникальность `pattern_id`;
- существование файлов;
- зависимости и циклы;
- несовместимости;
- формат паттернов;
- provenance;
- версии;
- fixtures;
- детерминированность поиска;
- запрещённые authority claims;
- запрещённые поля управления агентом;
- отсутствие копий AOS canonical sources;
- отсутствие lifecycle/approval/Risk Profile/execution authority логики.

### 18.2 Validators AOS-FARM

Только `AOS-FARM` проверяет:

- Specification;
- task graph;
- scope;
- readiness;
- Risk Profile;
- approval;
- lifecycle;
- Evidence;
- execution;
- protected/canonical changes;
- commit/push/merge/release;
- использование результата внешней библиотеки.

PASS библиотечного validator не является approval на подключение библиотеки к `AOS-FARM`.

## 19. Версионирование и подключение

`AOS-FARM` должен использовать фиксированную версию библиотеки.

Минимальная запись:

- `library_id`
- `library_version`
- `revision`
- `digest`
- `schema_version`

Запрещено:

- читать постоянно изменяемую удалённую ветку во время выполнения;
- скрыто обновлять библиотеку;
- автоматически заменять версию;
- использовать неизвестную schema version;
- продолжать при повреждённом manifest;
- считать digest доказательством качества или authenticity без отдельного механизма.

Честный предел первой интеграции: `DIGEST_BOUND`.

## 20. Правила добавления нового содержимого

Перед добавлением нового файла автор должен ответить:

- описывает ли файл функцию создаваемого приложения;
- повышает ли он качество, надёжность или скорость проектирования;
- является ли содержимое переиспользуемым;
- не принадлежит ли функция `AOS-FARM`;
- не управляет ли файл агентом;
- не управляет ли lifecycle;
- не создаёт ли approval;
- не назначает ли Risk Profile;
- не изменяет ли Source of Truth policy;
- есть ли provenance;
- есть ли условия применимости;
- есть ли failure paths;
- есть ли validation obligations;
- есть ли риск дублирования существующего паттерна;
- есть ли необходимость в новом паттерне вместо расширения существующего.

Если хотя бы один вопрос о границе ответственности остаётся неясным: `UNKNOWN_BLOCKED`.

## 21. Критерии отклонения изменения

Изменение должно быть отклонено или передано на human review, если оно:

- добавляет управление агентом или проектом;
- дублирует `AOS-FARM`;
- добавляет lifecycle, approval, Risk Profile assignment или execution authority;
- добавляет commit/push/merge/release logic;
- копирует canonical sources `AOS-FARM`;
- добавляет обязательную зависимость `AOS-FARM` от библиотеки;
- расширяет вход библиотеки до полного доступа к проекту;
- добавляет сетевое выполнение без явного контракта;
- добавляет model routing или agent routing;
- добавляет команды изменения пользовательского проекта;
- не имеет provenance;
- не имеет условий применимости;
- не имеет validation obligations;
- создаёт дублирующий `pattern_id`;
- скрыто меняет authority boundary.

## 22. Примеры правильного размещения

### 22.1 Восстановление пароля

В библиотеке:

- token expiration;
- single-use requirement;
- replay protection;
- account enumeration protection;
- rate limiting;
- session revocation variants;
- negative tests.

В `AOS-FARM`:

- создание задачи;
- назначение scope;
- Risk Profile;
- human checkpoint;
- разрешение на изменение кода;
- validation execution;
- Evidence review;
- commit/push boundaries.

### 22.2 Массовая рассылка

В библиотеке:

- unsubscribe;
- suppression list;
- batch processing;
- rate limiting;
- bounce handling;
- campaign stop;
- duplicate suppression.

В `AOS-FARM`:

- кто выполняет задачу;
- когда задача готова;
- разрешено ли менять файлы;
- какой checkpoint нужен;
- можно ли продолжать execution.

### 22.3 Миграция данных

В библиотеке:

- expand-contract approach;
- backfill;
- backward compatibility;
- rollback considerations;
- partial failure;
- reconciliation.

В `AOS-FARM`:

- destructive operation boundary;
- Risk Profile;
- human authorization;
- execution sequence;
- Evidence;
- approval.

## 23. Примеры неправильного размещения

Недопустимо добавлять в библиотеку:

- «агент должен запросить approval перед commit»;
- «при конфликте автоматически назначить HIGH_RISK_PROTECTED»;
- «после выбора паттерна автоматически начать Code Assembly Pipeline»;
- «если validator PASS, разрешить push»;
- «создать task graph и записать его как Source of Truth».

Причина во всех случаях одна: это управление проектом и authority, а не библиотечное инженерное знание.

## 24. Матрица ответственности

| Функция | AOS-FARM | AOS-Solution-Patterns |
|---|---|---|
| Управление агентом | Да | Нет |
| Управление проектом | Да | Нет |
| Интервью | Да | Нет |
| Specification | Да | Нет |
| Декомпозиция | Да | Нет |
| Task graph | Да | Нет |
| Risk Profile | Да | Нет |
| Approval | Да | Нет |
| Lifecycle | Да | Нет |
| Runtime Enforcement | Да | Нет |
| Protected/canonical control | Да | Нет |
| Commit/push/release | Да | Нет |
| Solution Patterns | Минимальный встроенный уровень | Основной каталог |
| Инженерные инварианты | Базовые обязательные | Расширенные |
| Failure paths | Базовые | Детализированные |
| Validation obligations | Интерпретирует и применяет | Предлагает |
| Поиск паттернов | Вызывает | Выполняет |
| Раскрытие зависимостей | Использует результат | Выполняет |
| Provenance паттернов | Проверяет пакет | Хранит |
| Работа без библиотеки | Обязательна | Не применимо |

## 25. Нормативные инварианты

Во всех файлах репозитория должны сохраняться:

- `PASS ≠ approval`
- `Evidence ≠ approval`
- `CI PASS ≠ approval`
- `UNKNOWN ≠ OK`
- `NOT_RUN ≠ PASS`
- `Human approval cannot be simulated`
- `Skeleton ≠ implementation`
- `Scope must not expand without explicit human permission`
- `Library result ≠ project decision`
- `Pattern match ≠ approval`
- `Pattern match ≠ execution authority`
- `Pattern recommendation ≠ Source of Truth`
- `Library availability ≠ project readiness`
- `Library PASS ≠ AOS-FARM PASS`

## 26. Статус документа

До отдельного human approval этот документ имеет статус `DRAFT`.

Он:

- не является approval;
- не изменяет lifecycle `AOS-FARM`;
- не разрешает подключение библиотеки;
- не авторизует commit, push, merge или release.

После review документ должен быть указан в:

- `README.md`;
- `AGENTS.md`;
- `CONTRIBUTING.md`;
- validator documentation;
- pull request checklist;
- `AOS-FARM` integration contract.

## 27. Финальное правило

`AOS-Solution-Patterns` должен оставаться:

- необязательной;
- версионированной;
- проверяемой;
- справочной;
- переиспользуемой;
- инженерной библиотекой.

Он не должен становиться:

- системой управления агентом;
- системой управления проектом;
- заменой `AOS-FARM`;
- источником approval;
- источником execution authority;
- источником lifecycle.

Окончательная граница:

```text
AOS-FARM управляет.

AOS-Solution-Patterns рекомендует.
```
