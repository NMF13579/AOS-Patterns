from __future__ import annotations

from typing import Dict, List, Set, Tuple

from .models import UXReviewRequest


def compute_existing_sets(request: UXReviewRequest) -> Dict[str, object]:
    pages = {page.page_id: page for page in request.pages}
    return {
        'page_ids': set(pages),
        'journey_ids': {j.journey_id for j in request.journeys},
        'page_elements': {(p.page_id, e) for p in request.pages for e in p.elements},
        'page_states': {(p.page_id, s) for p in request.pages for s in p.states},
        'page_actors': {p.page_id: set(p.actors) for p in request.pages},
        'existing_coverage': {
            'journeys': [j.journey_id for j in request.journeys],
            'pages': [p.page_id for p in request.pages],
        },
    }
