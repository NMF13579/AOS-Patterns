from __future__ import annotations

from typing import Dict, List

from .models import UXRegistry


def resolve_solution_links(selected_solution_patterns, registry: UXRegistry) -> List[dict]:
    resolved = []
    for pattern_id in selected_solution_patterns:
        link = registry.solution_links.get(pattern_id)
        if link:
            resolved.append(link.data)
    return resolved
