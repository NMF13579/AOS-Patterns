from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Mapping, Tuple


def dedupe(items):
    seen = set(); out = []
    for item in items:
        marker = repr(item)
        if marker not in seen:
            seen.add(marker); out.append(item)
    return out


@dataclass(frozen=True)
class UXPage:
    page_id: str
    actors: Tuple[str, ...]
    elements: Tuple[str, ...]
    states: Tuple[str, ...]

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> 'UXPage':
        return cls(str(data['page_id']), tuple(dict.fromkeys(map(str, data.get('actors', [])))), tuple(dict.fromkeys(map(str, data.get('elements', [])))), tuple(dict.fromkeys(map(str, data.get('states', [])))))

    def to_dict(self):
        return {'page_id': self.page_id, 'actors': list(self.actors), 'elements': list(self.elements), 'states': list(self.states)}


@dataclass(frozen=True)
class UXJourney:
    journey_id: str
    actor: str
    steps: Tuple[str, ...]

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> 'UXJourney':
        return cls(str(data['journey_id']), str(data['actor']), tuple(map(str, data.get('steps', []))))

    def to_dict(self):
        return {'journey_id': self.journey_id, 'actor': self.actor, 'steps': list(self.steps)}


@dataclass(frozen=True)
class UXReviewRequest:
    request_id: str
    schema_version: int
    selected_solution_patterns: Tuple[str, ...]
    actors: Tuple[str, ...]
    journeys: Tuple[UXJourney, ...]
    pages: Tuple[UXPage, ...]
    known_constraints: Dict[str, Any] = field(default_factory=dict)
    excluded_recommendations: Tuple[str, ...] = field(default_factory=tuple)
    library_version: str = ''

    def to_dict(self):
        out = {'request_id': self.request_id, 'schema_version': self.schema_version, 'selected_solution_patterns': list(self.selected_solution_patterns), 'actors': list(self.actors), 'journeys': [j.to_dict() for j in self.journeys], 'pages': [p.to_dict() for p in self.pages]}
        if self.known_constraints:
            out['known_constraints'] = self.known_constraints
        if self.excluded_recommendations:
            out['excluded_recommendations'] = list(self.excluded_recommendations)
        out['library_version'] = self.library_version
        return out


@dataclass(frozen=True)
class UXPattern:
    ux_pattern_id: str
    title: str
    category: str
    domain: str
    version: str
    maturity: str
    summary: str
    path: str
    data: Dict[str, Any]


@dataclass(frozen=True)
class UXRegistry:
    library_id: str
    registry_version: str
    patterns: Dict[str, UXPattern]
    solution_links: Dict[str, UXPattern]
    root: Path
    known_solution_ids: frozenset[str] = frozenset()


@dataclass(frozen=True)
class Suggestion:
    suggestion_id: str
    suggestion_type: str
    proposed_item: str
    source_solution_patterns: Tuple[str, ...]
    source_ux_patterns: Tuple[str, ...]
    reason: str
    importance: str
    applicability: Dict[str, Any]
    target: Dict[str, Any]
    decision_required: bool = True

    def to_dict(self):
        return {'suggestion_id': self.suggestion_id, 'suggestion_type': self.suggestion_type, 'proposed_item': self.proposed_item, 'source_solution_patterns': list(self.source_solution_patterns), 'source_ux_patterns': list(self.source_ux_patterns), 'reason': self.reason, 'importance': self.importance, 'applicability': self.applicability, 'target': self.target, 'decision_required': self.decision_required}


@dataclass(frozen=True)
class UXReviewReport:
    request_id: str
    schema_version: int
    library_id: str
    library_version: str
    review_status: str
    existing_coverage: Dict[str, Any]
    suggestions: Tuple[Suggestion, ...]
    conflicts: Tuple[Dict[str, Any], ...]
    unknowns: Tuple[Dict[str, Any], ...]
    authority: Dict[str, bool]
    provenance: Dict[str, Any]

    def to_dict(self):
        return {'request_id': self.request_id, 'schema_version': self.schema_version, 'library_id': self.library_id, 'library_version': self.library_version, 'review_status': self.review_status, 'existing_coverage': self.existing_coverage, 'suggestions': [s.to_dict() for s in self.suggestions], 'conflicts': list(self.conflicts), 'unknowns': list(self.unknowns), 'authority': self.authority, 'provenance': self.provenance}


@dataclass(frozen=True)
class ReviewOutcome:
    review_status: str
    exit_code: int
    report: UXReviewReport

    def to_dict(self):
        return self.report.to_dict()
