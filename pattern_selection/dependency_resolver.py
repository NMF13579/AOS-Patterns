from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple

from .models import Registry


class DependencyCycleError(RuntimeError):
    pass


class MissingPatternError(RuntimeError):
    pass


@dataclass(frozen=True)
class ResolvedDependency:
    pattern_id: str
    version: str
    required_by: Tuple[str, ...]


@dataclass(frozen=True)
class DependencyResolution:
    ordered: Tuple[ResolvedDependency, ...]
    trace: Tuple[str, ...]



def expand_required_patterns(primary_pattern_ids: List[str], registry: Registry) -> DependencyResolution:
    ordered: List[ResolvedDependency] = []
    required_by: Dict[str, List[str]] = {}
    visiting: List[str] = []
    visited: set[str] = set()
    trace: List[str] = []

    def visit(pid: str, parent: str | None) -> None:
        if pid in visiting:
            cycle = ' -> '.join(visiting + [pid])
            raise DependencyCycleError(cycle)
        if pid not in registry.patterns:
            raise MissingPatternError(pid)
        if parent:
            required_by.setdefault(pid, []).append(parent)
        if pid in visited:
            return
        visiting.append(pid)
        pat = registry.patterns[pid]
        for req in pat.required_patterns:
            trace.append(f'{pid} requires {req}')
            visit(req, pid)
        visiting.pop()
        visited.add(pid)
        ordered.append(ResolvedDependency(pid, pat.version, tuple(required_by.get(pid, []))))

    for pid in primary_pattern_ids:
        visit(pid, None)
    # dedupe while preserving order and required_by provenance
    seen: set[str] = set()
    final: List[ResolvedDependency] = []
    for dep in ordered:
        if dep.pattern_id in seen:
            continue
        seen.add(dep.pattern_id)
        final.append(ResolvedDependency(dep.pattern_id, dep.version, tuple(required_by.get(dep.pattern_id, []))))
    return DependencyResolution(tuple(final), tuple(trace))
