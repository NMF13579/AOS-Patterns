---
{
  "blueprint_id": "SOL-DATA-MIGRATION-COMPATIBILITY-BLUEPRINT",
  "pattern_id": "SOL-DATA-MIGRATION-COMPATIBILITY",
  "title": "Data migration compatibility Task Blueprint",
  "version": "0.1.0",
  "status": "DRAFT",
  "last_reviewed": "2026-12-26"
}
---

# Data migration compatibility

[Контракт](../patterns/data/sol-data-migration-compatibility.md)

Исходная версия → расширение → перенос и сверка → удаление устаревшего после ухода потребителей

Проверить заполненную предыдущую версию, обрыв на середине и повтор перед удалением старого поля.

- Clean install and populated upgrade converge on target schema with preserved records and permissions
- Interrupted backfill resumes safely or rolls back and altered migration history is reported
- Conditional · If old clients coexist their supported operations still work during transition
