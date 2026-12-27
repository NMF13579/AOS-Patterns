from __future__ import annotations

from pathlib import Path
from typing import Any

from .formats import load_data
from .models import UXJourney, UXPage, UXReviewRequest

ALLOWED_SCHEMA = 1
FORBIDDEN_FIELDS = {'approval_granted', 'risk_profile_assigned', 'lifecycle_changed', 'execution_authorized', 'commit_authorized', 'push_authorized'}
KNOWN_STATES = {'initial','loading','empty','success','validation_error','network_error','permission_denied','not_found','rate_limited','session_expired','partial_failure','disabled','submitting','submitted','draft','review_ready','delivery_progress','expired_token','consumed_token'}

class UXRequestLoaderError(ValueError):
    pass


def _contains_forbidden(value: Any) -> bool:
    if isinstance(value, dict):
        for k, v in value.items():
            if k in FORBIDDEN_FIELDS or _contains_forbidden(v):
                return True
    elif isinstance(value, list):
        return any(_contains_forbidden(v) for v in value)
    return False


def load_ux_review_request(path: Path) -> UXReviewRequest:
    data = load_data(path)
    if not isinstance(data, dict) or not data:
        raise UXRequestLoaderError('empty request')
    if _contains_forbidden(data):
        raise UXRequestLoaderError('authority fields are not allowed')
    for key in ['request_id','schema_version','selected_solution_patterns','actors','journeys','pages']:
        if key not in data:
            raise UXRequestLoaderError(f'missing {key}')
    if int(data['schema_version']) != ALLOWED_SCHEMA:
        raise UXRequestLoaderError('unsupported schema')
    actors = tuple(dict.fromkeys(map(str, data.get('actors', []))))
    if not actors:
        raise UXRequestLoaderError('actors required')
    pages = tuple(UXPage.from_dict(item) for item in data.get('pages', []))
    journeys = tuple(UXJourney.from_dict(item) for item in data.get('journeys', []))
    page_ids = [p.page_id for p in pages]
    if len(page_ids) != len(set(page_ids)):
        raise UXRequestLoaderError('duplicate page id')
    journey_ids = [j.journey_id for j in journeys]
    if len(journey_ids) != len(set(journey_ids)):
        raise UXRequestLoaderError('duplicate journey id')
    for page in pages:
        if not set(page.actors).issubset(set(actors)):
            raise UXRequestLoaderError('page references unknown actor')
        for state in page.states:
            if state not in KNOWN_STATES:
                raise UXRequestLoaderError('unknown state')
    known_constraints = dict(data.get('known_constraints', {}) or {})
    def _scan(v):
        if isinstance(v, str) and '..' in v:
            raise UXRequestLoaderError('path traversal')
        if isinstance(v, dict):
            for x in v.values(): _scan(x)
        elif isinstance(v, list):
            for x in v: _scan(x)
    _scan(known_constraints)
    page_set = set(page_ids)
    for journey in journeys:
        if journey.actor not in actors:
            raise UXRequestLoaderError('journey references unknown actor')
        if any(step not in page_set for step in journey.steps):
            raise UXRequestLoaderError('journey references missing page')
    return UXReviewRequest(
        request_id=str(data['request_id']),
        schema_version=int(data['schema_version']),
        selected_solution_patterns=tuple(dict.fromkeys(map(str, data.get('selected_solution_patterns', [])))),
        actors=actors,
        journeys=journeys,
        pages=pages,
        known_constraints=known_constraints,
        excluded_recommendations=tuple(dict.fromkeys(map(str, data.get('excluded_recommendations', [])))),
        library_version=str(data.get('library_version', '')),
    )
