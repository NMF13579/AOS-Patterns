from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Sequence, Tuple

from .models import Conflict, Registry



def _safe_default_key(text: str) -> str:
    return text.lower().replace(' ', '_').replace('-', '_')



def _opposite(a: str, b: str) -> bool:
    aa = _safe_default_key(a)
    bb = _safe_default_key(b)
    negs = ('no_', 'not_', 'never_', 'without_', 'disable_', 'do_not_')
    for n in negs:
        if aa.startswith(n) and aa[len(n):] == bb:
            return True
        if bb.startswith(n) and bb[len(n):] == aa:
            return True
    return False



def check_compatibility(selected_pattern_ids: Sequence[str], registry: Registry, excluded_pattern_ids: Sequence[str] | None = None) -> List[Conflict]:
    excluded = set(excluded_pattern_ids or [])
    selected = [pid for pid in selected_pattern_ids if pid in registry.patterns]
    conflicts: List[Conflict] = []
    selected_set = set(selected)
    for pid in selected:
        pat = registry.patterns[pid]
        for bad in pat.incompatible_patterns:
            if bad in selected_set:
                pair = tuple(sorted({pid, bad}))
                conflicts.append(Conflict(pair, 'incompatible patterns', ('remove one of the patterns',), True))
        if pid in excluded:
            conflicts.append(Conflict((pid,), 'excluded required pattern', ('remove from excluded_patterns',), True))
    # simple safe-default conflict check
    for i, a in enumerate(selected):
        pa = registry.patterns[a]
        for b in selected[i + 1:]:
            pb = registry.patterns[b]
            for da in pa.safe_defaults:
                for db in pb.safe_defaults:
                    if _opposite(da, db):
                        conflicts.append(Conflict(tuple(sorted((a, b))), 'conflicting safe defaults', ('choose one default policy',), True))
    # de-dup
    uniq = []
    seen = set()
    for c in conflicts:
        key = (c.patterns, c.reason)
        if key not in seen:
            seen.add(key)
            uniq.append(c)
    return uniq
