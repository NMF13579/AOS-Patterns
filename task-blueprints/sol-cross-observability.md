---
{
  "blueprint_id": "SOL-CROSS-OBSERVABILITY-BLUEPRINT",
  "pattern_id": "SOL-CROSS-OBSERVABILITY",
  "title": "Operational diagnostics Task Blueprint",
  "version": "0.1.0",
  "status": "DRAFT",
  "last_reviewed": "2026-12-26"
}
---

# Operational diagnostics

[Контракт](../patterns/cross-cutting/sol-cross-observability.md)

Код события и версия → разрешённая корреляция → измерение компонента

Сопоставить тестовый отказ с версией и временем события, затем проверить поведение при пропуске измерения.

- Synthetic failure correlates with the correct component and build
- Missing observations remain unknown and event data excludes submitted content
- Conditional · If events arrive late preserve the original event time
