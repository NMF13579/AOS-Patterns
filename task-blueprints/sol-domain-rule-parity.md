---
{
  "blueprint_id": "SOL-DOMAIN-RULE-PARITY-BLUEPRINT",
  "pattern_id": "SOL-DOMAIN-RULE-PARITY",
  "title": "Domain rule parity Task Blueprint",
  "version": "0.1.0",
  "status": "DRAFT",
  "last_reviewed": "2026-12-26"
}
---

# Domain rule parity

[Контракт](../patterns/domain/sol-domain-rule-parity.md)

Набор контрольных входов → вычислители → проверка значения, статуса и версии

На фиксированной версии сравнить каждую сторону с эталоном, включая неоднозначный и пустой исходы.

- Both evaluators reproduce independent expected outcomes on boundary inputs
- Two equally incorrect outputs fail the oracle and null is distinct from zero
- Conditional · If a snapshot is stale its result follows the documented freshness rule
