# Pull Request Checklist

Reference policy: `docs/repository-scope-and-content-policy.md` (`AOS-SP-REPOSITORY-SCOPE`).

## Boundary checks

- [ ] Изменение остаётся внутри зоны ответственности `AOS-Solution-Patterns`.
- [ ] Изменение не переносит в библиотеку управление агентом, проектом, lifecycle, approval, Risk Profile или execution authority.
- [ ] Изменение не делает `AOS-FARM` зависимым от этой библиотеки как обязательного управляющего слоя.
- [ ] Изменение не копирует canonical sources `AOS-FARM`.

## Content checks

- [ ] Новый файл описывает инженерное знание о создаваемой системе, а не процесс управления проектом.
- [ ] Есть provenance или явное обоснование, почему файл не требует provenance.
- [ ] Есть applies/does_not_apply/failure paths/validation obligations, если это pattern content.
- [ ] Нет запрещённых полей вроде `approval_granted`, `risk_profile`, `execution_authorized`, `next_task`, `agent_assignment`.

## Selection engine checks

- [ ] Structured request/report boundary не расширен скрыто.
- [ ] Pattern Selection Engine не превратился в router, dispatcher или execution controller.
- [ ] Selection result по-прежнему не равен approval.
- [ ] Integration templates остаются non-authoritative.

## Validation checks

- [ ] `python3 validators/validate_library.py`
- [ ] `python3 validators/validate_library.py --json`
- [ ] `python3 -m unittest discover -s tests -v`
- [ ] `git diff --check`

## Human review triggers

- [ ] Если изменение затрагивает boundary между `AOS-FARM` и `AOS-Solution-Patterns`, оно явно помечено для human review.
- [ ] Если хотя бы один вопрос о границе ответственности остаётся неясным, решение переведено в `UNKNOWN_BLOCKED`, а не скрыто принято.
