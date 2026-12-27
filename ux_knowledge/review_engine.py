from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from .models import ReviewOutcome, UXReviewReport
from .registry_loader import UXRegistryLoaderError, load_ux_registry
from .request_loader import UXRequestLoaderError, load_ux_review_request
from .solution_link_resolver import resolve_solution_links
from .completeness_checker import compute_existing_sets
from .suggestion_builder import build_suggestions

STATUS_TO_EXIT = {'REVIEW_COMPLETE': 0, 'REVIEW_COMPLETE_WITH_SUGGESTIONS': 10, 'INVALID_REQUEST': 30, 'INVALID_UX_LIBRARY': 31, 'UNSUPPORTED_SCHEMA': 32, 'UNKNOWN_BLOCKED': 50}


def _error_report(request_id: str, status: str, library_version: str = 'UNKNOWN') -> UXReviewReport:
    return UXReviewReport(request_id=request_id, schema_version=1, library_id='AOS-SOLUTION-PATTERNS', library_version=library_version, review_status=status, existing_coverage={'journeys': [], 'pages': []}, suggestions=tuple(), conflicts=tuple(), unknowns=tuple(), authority={'project_updated': False, 'approval_granted': False, 'execution_authorized': False, 'risk_profile_assigned': False, 'lifecycle_changed': False}, provenance={'engine': 'ux_knowledge.review_engine'})


def review_from_paths(request_path: Path, ux_registry_path: Path, solution_registry_path: Path) -> ReviewOutcome:
    request_id = request_path.name
    try:
        request = load_ux_review_request(request_path)
        request_id = request.request_id
    except (UXRequestLoaderError, ValueError, TypeError, KeyError, OSError) as exc:
        status = 'UNSUPPORTED_SCHEMA' if 'unsupported schema' in str(exc) else 'INVALID_REQUEST'
        return ReviewOutcome(status, STATUS_TO_EXIT[status], _error_report(request_id, status))
    try:
        registry = load_ux_registry(ux_registry_path, solution_registry_path)
    except (UXRegistryLoaderError, ValueError, TypeError, KeyError, OSError):
        status = 'INVALID_UX_LIBRARY'
        return ReviewOutcome(status, STATUS_TO_EXIT[status], _error_report(request.request_id, status))
    if (request.library_version != registry.registry_version or not request.selected_solution_patterns
            or not set(request.selected_solution_patterns).issubset(registry.known_solution_ids)):
        status = 'INVALID_REQUEST'
        return ReviewOutcome(status, STATUS_TO_EXIT[status], _error_report(request.request_id, status, registry.registry_version))
    links = resolve_solution_links(request.selected_solution_patterns, registry)
    unlinked = tuple({'pattern_id': pid, 'reason': 'No linked UX knowledge; use project requirements'}
                     for pid in request.selected_solution_patterns if pid not in registry.solution_links)
    existing = compute_existing_sets(request)
    suggestions: List[dict] = []
    state_suggestion_keys = set()
    page_ids = existing['page_ids']
    page_elements = existing['page_elements']
    page_states = existing['page_states']
    page_actors = existing['page_actors']
    journey_ids = existing['journey_ids']
    for link in links:
        ux_ids = [registry.solution_links[sol].ux_pattern_id for sol in link.get('linked_solution_patterns', []) if sol in registry.solution_links]
        source_solution = tuple(link.get('linked_solution_patterns', []) or link.get('required_solution_patterns', []))
        for req in link.get('required_pages', []):
            page_id = req['page_id']
            if page_id not in page_ids:
                suggestions.append({'suggestion_type': 'missing_page', 'proposed_item': page_id, 'source_solution_patterns': source_solution, 'source_ux_patterns': ux_ids, 'reason': f'{page_id} is implied by selected solution pattern', 'importance': 'REQUIRED_FOR_SELECTED_PATTERN', 'target': {'page_id': page_id}})
        for flow in link.get('required_flows', []):
            journey_id = flow['journey_id']
            if journey_id not in journey_ids:
                suggestions.append({'suggestion_type': 'missing_flow', 'proposed_item': journey_id, 'source_solution_patterns': source_solution, 'source_ux_patterns': ux_ids, 'reason': f'{journey_id} is implied by selected solution pattern', 'importance': 'REQUIRED_FOR_SELECTED_PATTERN', 'target': {'journey_id': journey_id}})
        for req in link.get('required_elements', []):
            key = (req['page_id'], req['element_id'])
            if key not in page_elements:
                suggestions.append({'suggestion_type': 'missing_element', 'proposed_item': req['element_id'], 'source_solution_patterns': source_solution, 'source_ux_patterns': ux_ids, 'reason': f"{req['element_id']} is missing on {req['page_id']}", 'importance': 'REQUIRED_FOR_SELECTED_PATTERN', 'target': {'page_id': req['page_id']}})
        for req in link.get('required_states', []):
            key = (req['page_id'], req['state_id'])
            if key not in page_states:
                state_suggestion_keys.add(key)
                suggestions.append({'suggestion_type': 'missing_state', 'proposed_item': req['state_id'], 'source_solution_patterns': source_solution, 'source_ux_patterns': ux_ids, 'reason': f"{req['state_id']} state is missing on {req['page_id']}", 'importance': 'REQUIRED_FOR_SELECTED_PATTERN', 'target': {'page_id': req['page_id']}})
        for req in link.get('failure_paths', []):
            key = (req['page_id'], req['state_id'])
            if key not in page_states and key not in state_suggestion_keys:
                suggestions.append({'suggestion_type': 'missing_failure_path', 'proposed_item': req['state_id'], 'source_solution_patterns': source_solution, 'source_ux_patterns': ux_ids, 'reason': f"Failure path {req['state_id']} is missing on {req['page_id']}", 'importance': 'REQUIRED_FOR_SELECTED_PATTERN', 'target': {'page_id': req['page_id']}})
        # access conflicts are checked against archetype actor expectations below
    expected_actors = {}
    for pat in registry.patterns.values():
        if pat.category not in {'page_archetype', 'role_access_check'}:
            continue
        for req in pat.data.get('required_pages', []):
            page_id = req.get('page_id')
            actors = tuple(req.get('actors', []))
            if page_id and actors:
                expected_actors.setdefault(page_id, set()).update(actors)
    for page_id, actual_actors in page_actors.items():
        allowed = expected_actors.get(page_id)
        if allowed and not set(actual_actors).issubset(set(allowed)):
            suggestions.append({'suggestion_type': 'possible_access_conflict', 'proposed_item': page_id, 'source_solution_patterns': tuple(request.selected_solution_patterns), 'source_ux_patterns': tuple(sorted(p.ux_pattern_id for p in registry.patterns.values() if p.category in {'page_archetype','role_access_check'} and any(req.get('page_id') == page_id for req in p.data.get('required_pages', [])))), 'reason': f'Actors on {page_id} are broader than recommended', 'importance': 'POSSIBLE_CONFLICT', 'target': {'page_id': page_id}})

    suggestions_out = build_suggestions(suggestions)
    status = 'UNKNOWN_BLOCKED' if unlinked else ('REVIEW_COMPLETE_WITH_SUGGESTIONS' if suggestions_out else 'REVIEW_COMPLETE')
    report = UXReviewReport(request_id=request.request_id, schema_version=request.schema_version, library_id='AOS-SOLUTION-PATTERNS', library_version=registry.registry_version, review_status=status, existing_coverage=existing['existing_coverage'], suggestions=suggestions_out, conflicts=tuple(), unknowns=unlinked, authority={'project_updated': False, 'approval_granted': False, 'execution_authorized': False, 'risk_profile_assigned': False, 'lifecycle_changed': False}, provenance={'selected_solution_patterns': list(request.selected_solution_patterns), 'resolved_ux_patterns': [link['ux_pattern_id'] for link in links]})
    return ReviewOutcome(status, STATUS_TO_EXIT[status], report)
