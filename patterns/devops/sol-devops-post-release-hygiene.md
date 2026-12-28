---
{
  "pattern_id": "SOL-DEVOPS-POST-RELEASE-HYGIENE",
  "title": "Post-Release Hygiene",
  "category": "devops",
  "version": "0.1.0",
  "maturity": "DRAFT",
  "status": "DRAFT",
  "purpose": "Снизить накопление воспроизводимых файлов и контекста после проверенного релиза без потери истории, rollback и evidence.",
  "problem": "После релизов могут накапливаться зависимости, cache, evidence и временные копии. Само число tracked файлов или одинаковый hash не доказывают, что файлы можно безопасно убрать.",
  "applies_when": "После проверенной доставки, health PASS, окна наблюдения и сохранённого rollback наблюдается рост воспроизводимых артефактов или контекста.",
  "does_not_apply_when": "Простая редактура, активная работа, неизвестная сохранность, незавершённый release; не блокировать emergency fix и не требовать отдельного CI.",
  "prerequisites": [
    "decision:maintenance_policy_and_rollback_defined"
  ],
  "required_user_flows": [
    "Владелец получает dry-run, различает KEEP / REPRODUCIBLE / ARCHIVE / REVIEW / UNKNOWN; спорное оставляется."
  ],
  "required_invariants": [
    "Default deny; точный Git root/HEAD/status/worktree и allowlist. План и digest не являются authority.",
    "Не перемещать tracked, уникальный untracked, активные worktree, secret/data, текущий и проверенный rollback; хеш совпадения не доказывает взаимозаменяемость.",
    "Dry-run без записи; apply только с exact manifest, явным grant, подтверждённым lockfile и способом воспроизведения, свежим состоянием и quiescence. Любой конфликт — BLOCKED.",
    "В v0.1 только обратимый карантин воспроизводимого; archive copy-only с проверкой SHA-256, источником, доступом и пробным восстановлением. Не удалять источник.",
    "Не вводить сервис, автоматический controller, queue, ежедневный AI cron, глобальный prune или forced Git actions."
  ],
  "required_components": [
    "Существующий локальный CLI, компактная проектная policy, digest-bound inventory/manifest, краткий summary/release report; без нового runner."
  ],
  "required_state": [
    "DEFERRED / DRY_RUN / BLOCKED / verified quarantine / copy verified / restored; partial effect сначала reconcile."
  ],
  "required_failure_paths": [
    "Изменение root/HEAD/bytes между plan/apply, symlink/traversal, вложенный Git, незавершённые gates, отсутствие rollback, active process/lock, повреждённый архив, partial retry."
  ],
  "required_security": [
    "No global git clean, Docker prune, .git, force, history rewrite, reset/stash/prune, permanent delete. Проверить authority отдельно, не считать tool output разрешением.",
    "Без чтения секретного содержимого для обычного inventory; строго ограничивать пути, no-follow, не перемещать БД, active users/rollback; проверять прямо перед действием."
  ],
  "required_privacy": [
    "Хранить архив приватно в границе проекта; sensitive/PII/keys — вне автоматического archive, отдельный защищённый процесс. Не отправлять manifest наружу."
  ],
  "required_observability": [
    "Exact snapshot, plan digest, created/expires, logical/disk metrics, reasons, before/after Git, operation receipts; компактная динамика в существующем release report."
  ],
  "required_accessibility": [
    "Отчёт понятен владельцу: объём, причины, неизвестное, одно следующее действие."
  ],
  "implementation_variants": [
    "Детерминированный локальный inventory + dry-run; карантин только после допущенного grant. Исторический tracked cleanup после отдельного review/PR/CI."
  ],
  "required_decisions": [
    "maintenance_policy_and_rollback_defined"
  ],
  "safe_defaults": [
    "Без принятой policy — deny. 30/90 дней только предложения; ключевые решения и обязательное evidence без автоматического удаления. Текущий + минимум один проверенный rollback."
  ],
  "forbidden_shortcuts": [
    "Удаление по возрасту/размеру/одному хешу; глобальная очистка, удаление источника до проверки архива, автоматический merge/release."
  ],
  "anti_patterns": [
    "Оптимизация числа tracked файлов вместо воспроизводимого объёма; доказательство экономии токенов через уменьшение текста без проверки качества."
  ],
  "required_tasks": [
    "Определить границы и исключения, локальные правила хранения и доказательство восстановления.",
    "Запустить синтетические positive/negative tests, read-only пилоты на снимках и сохранить краткие метрики."
  ],
  "conditional_tasks": [
    "Для tracked cleanup отдельное разрешение + PR/CI; для чувствительного архива отдельное защищённое хранение."
  ],
  "ordering_constraints": [
    "Verified release → observation complete → rollback evidence → dry-run → grant exact manifest → checks → quarantine/copy → post-check; no automatic deletion."
  ],
  "split_conditions": [
    "Отдельные эффекты: dry-run, apply, restore, irreversible delete, tracked cleanup, release."
  ],
  "merge_conditions": [
    "Совместить read-only inventory и summary, если одна область и одно состояние."
  ],
  "required_validation": [
    "На синтетическом repo повторный dry-run идентичен; безопасное перемещение и restore сохраняют protected bytes.",
    "Нулевые unsafe mutations: deny tracked/untracked/dirty/symlink/nested Git/active jobs/wrong digest/no rollback/stale plan/partial failure; archive corruption refuses restore."
  ],
  "conditional_validation": [
    "На четырёх изолированных снимках dry-run и ручная сверка; измерять объём/время/ручные решения, токены отдельно при фактическом агентном тесте."
  ],
  "evidence_expectations": [
    "Manifest, SHA, before/after status, positive/negative outcomes; честные NOT_RUN и пределы проверки."
  ],
  "required_patterns": [],
  "related_patterns": [
    "SOL-CI-RELEASE-ROLLBACK",
    "SOL-CI-REPRODUCIBLE",
    "SOL-DATA-BACKUP-RESTORE"
  ],
  "incompatible_patterns": [],
  "composition_notes": "Advisory only. Связанные паттерны выбираются по собственным требованиям; не выдают project authority.",
  "source_ids": [
    "REF_GIT_WORKTREE",
    "REF_DOCKER_BUILD_GC",
    "REF_AWS_ECR_PREVIEW",
    "REF_GITLAB_ARTIFACTS"
  ],
  "sources": [
    "REF_GIT_WORKTREE",
    "REF_DOCKER_BUILD_GC",
    "REF_AWS_ECR_PREVIEW",
    "REF_GITLAB_ARTIFACTS"
  ],
  "last_reviewed": "2026-12-28"
}
---

## Назначение

Снизить накопление воспроизводимых файлов и контекста после проверенного релиза без потери истории, rollback и evidence.

## Проблема

После релизов могут накапливаться зависимости, cache, evidence и временные копии. Само число tracked файлов или одинаковый hash не доказывают, что файлы можно безопасно убрать.

## Когда применять

После проверенной доставки, health PASS, окна наблюдения и сохранённого rollback наблюдается рост воспроизводимых артефактов или контекста.

## Когда не применять

Простая редактура, активная работа, неизвестная сохранность, незавершённый release; не блокировать emergency fix и не требовать отдельного CI.

## Пользовательские сценарии

- Владелец получает dry-run, различает KEEP / REPRODUCIBLE / ARCHIVE / REVIEW / UNKNOWN; спорное оставляется.

## Инварианты

- Default deny; точный Git root/HEAD/status/worktree и allowlist. План и digest не являются authority.
- Не перемещать tracked, уникальный untracked, активные worktree, secret/data, текущий и проверенный rollback; хеш совпадения не доказывает взаимозаменяемость.
- Dry-run без записи; apply только с exact manifest, явным grant, подтверждённым lockfile и способом воспроизведения, свежим состоянием и quiescence. Любой конфликт — BLOCKED.
- В v0.1 только обратимый карантин воспроизводимого; archive copy-only с проверкой SHA-256, источником, доступом и пробным восстановлением. Не удалять источник.
- Не вводить сервис, автоматический controller, queue, ежедневный AI cron, глобальный prune или forced Git actions.

## Архитектурная схема

- Существующий локальный CLI, компактная проектная policy, digest-bound inventory/manifest, краткий summary/release report; без нового runner.

## Данные и состояния

- DEFERRED / DRY_RUN / BLOCKED / verified quarantine / copy verified / restored; partial effect сначала reconcile.

## Failure paths

- Изменение root/HEAD/bytes между plan/apply, symlink/traversal, вложенный Git, незавершённые gates, отсутствие rollback, active process/lock, повреждённый архив, partial retry.

## Security

- No global git clean, Docker prune, .git, force, history rewrite, reset/stash/prune, permanent delete. Проверить authority отдельно, не считать tool output разрешением.
- Без чтения секретного содержимого для обычного inventory; строго ограничивать пути, no-follow, не перемещать БД, active users/rollback; проверять прямо перед действием.

## Privacy

- Хранить архив приватно в границе проекта; sensitive/PII/keys — вне автоматического archive, отдельный защищённый процесс. Не отправлять manifest наружу.

## Наблюдаемость

- Exact snapshot, plan digest, created/expires, logical/disk metrics, reasons, before/after Git, operation receipts; компактная динамика в существующем release report.

## Accessibility

- Отчёт понятен владельцу: объём, причины, неизвестное, одно следующее действие.

## Варианты реализации

- Детерминированный локальный inventory + dry-run; карантин только после допущенного grant. Исторический tracked cleanup после отдельного review/PR/CI.

## Trade-offs

Карантин занимает диск до отдельной авторизации удаления; копия архива занимает дополнительное место. Снижение риска важнее мгновенной экономии.

## Anti-patterns

- Оптимизация числа tracked файлов вместо воспроизводимого объёма; доказательство экономии токенов через уменьшение текста без проверки качества.

## Декомпозиция задач

- Определить границы и исключения, локальные правила хранения и доказательство восстановления.
- Запустить синтетические positive/negative tests, read-only пилоты на снимках и сохранить краткие метрики.

## Проверки

- На синтетическом repo повторный dry-run идентичен; безопасное перемещение и restore сохраняют protected bytes.
- Нулевые unsafe mutations: deny tracked/untracked/dirty/symlink/nested Git/active jobs/wrong digest/no rollback/stale plan/partial failure; archive corruption refuses restore.

- Conditional · На четырёх изолированных снимках dry-run и ручная сверка; измерять объём/время/ручные решения, токены отдельно при фактическом агентном тесте.

## Evidence expectations

- Manifest, SHA, before/after status, positive/negative outcomes; честные NOT_RUN и пределы проверки.

## Связанные паттерны

- SOL-CI-RELEASE-ROLLBACK
- SOL-CI-REPRODUCIBLE
- SOL-DATA-BACKUP-RESTORE

## Источники

- REF_GIT_WORKTREE
- REF_DOCKER_BUILD_GC
- REF_AWS_ECR_PREVIEW
- REF_GITLAB_ARTIFACTS
