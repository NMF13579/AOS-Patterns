from __future__ import annotations

from typing import Dict, Iterable, List, Tuple

from .models import Suggestion

ALLOWED_IMPORTANCE = {'REQUIRED_BY_REQUEST','REQUIRED_FOR_SELECTED_PATTERN','CONDITIONAL','RECOMMENDED','OPTIONAL','POSSIBLE_CONFLICT'}


def build_suggestions(items: Iterable[dict]) -> Tuple[Suggestion, ...]:
    ordered = sorted(items, key=lambda x: (x['suggestion_type'], x['proposed_item'], json_target(x.get('target', {})), tuple(x.get('source_solution_patterns', [])), tuple(x.get('source_ux_patterns', []))))
    out = []
    seen = set()
    for idx, item in enumerate(ordered, start=1):
        key = (item['suggestion_type'], item['proposed_item'], json_target(item.get('target', {})))
        if key in seen:
            continue
        seen.add(key)
        importance = item['importance']
        if importance not in ALLOWED_IMPORTANCE:
            raise ValueError('unsupported importance')
        out.append(Suggestion(suggestion_id=f'UX-SUG-{idx:03d}', suggestion_type=item['suggestion_type'], proposed_item=item['proposed_item'], source_solution_patterns=tuple(item.get('source_solution_patterns', [])), source_ux_patterns=tuple(item.get('source_ux_patterns', [])), reason=item['reason'], importance=importance, applicability=item.get('applicability', {'status': 'APPLIES', 'reason': 'selected pattern requires review'}), target=item.get('target', {}), decision_required=True))
    return tuple(out)


def json_target(target: Dict[str, object]) -> str:
    return '|'.join(f'{k}={target[k]}' for k in sorted(target))
