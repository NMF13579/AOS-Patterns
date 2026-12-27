from __future__ import annotations

import json
from pathlib import Path
from repo_runtime import confined_path
from pattern_selection.registry_loader import load_registry, RegistryLoaderError
from typing import Dict

from .formats import load_data
from .models import UXPattern, UXRegistry


class UXRegistryLoaderError(ValueError):
    pass


def _safe_path(root: Path, rel: str) -> Path:
    p = Path(rel)
    if p.is_absolute() or '..' in p.parts:
        raise UXRegistryLoaderError('path traversal')
    try:
        return confined_path(root, p)
    except (ValueError, OSError, RuntimeError) as exc:
        raise UXRegistryLoaderError('unsafe pattern path') from exc


def load_ux_registry(path: Path, solution_registry_path: Path) -> UXRegistry:
    path = path.absolute()
    root = path.parents[1]
    try:
        path = confined_path(root, path)
        solution_registry_path = solution_registry_path.absolute()
        if solution_registry_path.parent != root:
            raise ValueError('SOL and UX registries must share a snapshot root')
        sol = load_registry(confined_path(root, solution_registry_path))
        data = load_data(path)
    except (ValueError, OSError, RuntimeError, RegistryLoaderError) as exc:
        raise UXRegistryLoaderError('unsafe or inconsistent registry') from exc
    if not isinstance(data, dict) or 'patterns' not in data:
        raise UXRegistryLoaderError('malformed registry')
    if data.get('library_id') != sol.library_id or data.get('schema_version') != 1 or data.get('registry_version') != sol.library_version:
        raise UXRegistryLoaderError('registry identity/version mismatch')
    known_solution_ids = set(sol.patterns)
    patterns: Dict[str, UXPattern] = {}
    solution_links: Dict[str, UXPattern] = {}
    for entry in data.get('patterns', []):
        resolved = _safe_path(root, entry['path'])
        obj = load_data(resolved)
        if not isinstance(obj, dict) or any(not entry.get(key) or entry.get(key) != obj.get(key) for key in ('ux_pattern_id', 'version', 'maturity', 'category', 'domain', 'title')):
            raise UXRegistryLoaderError('registry/card identity mismatch')
        uxid = str(obj['ux_pattern_id'])
        if uxid in patterns:
            raise UXRegistryLoaderError('duplicate ux pattern id')
        if not obj.get('sources'):
            raise UXRegistryLoaderError('missing provenance')
        if any(key in json.dumps(obj, ensure_ascii=False) for key in ['approval_granted', 'execution_authorized', 'risk_profile_assigned', 'lifecycle_changed']):
            raise UXRegistryLoaderError('authority claim in ux pattern')
        for sol in obj.get('required_solution_patterns', []) + obj.get('related_solution_patterns', []) + obj.get('linked_solution_patterns', []):
            if sol and str(sol).startswith('SOL-') and sol not in known_solution_ids:
                raise UXRegistryLoaderError('missing source pattern link')
        pat = UXPattern(ux_pattern_id=uxid, title=str(obj['title']), category=str(obj['category']), domain=str(obj['domain']), version=str(obj['version']), maturity=str(obj['maturity']), summary=str(obj['summary']), path=entry['path'], data=obj)
        patterns[uxid] = pat
        if pat.category == 'solution_to_ux_link':
            for sol in obj.get('linked_solution_patterns', []) or obj.get('required_solution_patterns', []):
                if sol in solution_links:
                    raise UXRegistryLoaderError('dependency cycle')
                solution_links[sol] = pat
    return UXRegistry(library_id=str(data.get('library_id', 'AOS-SOLUTION-PATTERNS')), registry_version=str(data.get('registry_version', '0.1.0')), patterns=patterns, solution_links=solution_links, root=root, known_solution_ids=frozenset(known_solution_ids))
