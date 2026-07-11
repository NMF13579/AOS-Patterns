from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple


def normalize_token(value: str) -> str:
    return ''.join(ch.lower() if ch.isalnum() else '_' for ch in value).strip('_')


def dedupe_preserve_order(items: Sequence[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def stable_sorted(items: Iterable[str]) -> List[str]:
    return sorted(dedupe_preserve_order(list(items)))


@dataclass(frozen=True)
class AcceptanceCriterion:
    criterion_id: str
    capabilities: Tuple[str, ...]

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> 'AcceptanceCriterion':
        return cls(
            criterion_id=str(data['criterion_id']),
            capabilities=tuple(dedupe_preserve_order([normalize_token(x) for x in data.get('capabilities', [])])),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {'criterion_id': self.criterion_id, 'capabilities': list(self.capabilities)}


@dataclass(frozen=True)
class Requirement:
    requirement_id: str
    acceptance_criteria: Tuple[AcceptanceCriterion, ...]

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> 'Requirement':
        return cls(
            requirement_id=str(data['requirement_id']),
            acceptance_criteria=tuple(AcceptanceCriterion.from_dict(x) for x in data.get('acceptance_criteria', [])),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            'requirement_id': self.requirement_id,
            'acceptance_criteria': [c.to_dict() for c in self.acceptance_criteria],
        }


@dataclass(frozen=True)
class SelectionRequest:
    request_id: str
    schema_version: int
    capabilities: Tuple[str, ...]
    requirements: Tuple[Requirement, ...]
    constraints: Dict[str, Any] = field(default_factory=dict)
    explicit_decisions: Dict[str, Any] = field(default_factory=dict)
    unknowns: Tuple[str, ...] = field(default_factory=tuple)
    excluded_patterns: Tuple[str, ...] = field(default_factory=tuple)
    preferred_patterns: Tuple[str, ...] = field(default_factory=tuple)
    provenance: Optional[RequestProvenance] = None

    @property
    def normalized_capabilities(self) -> Tuple[str, ...]:
        return tuple(dedupe_preserve_order([normalize_token(x) for x in self.capabilities]))

    @property
    def normalized_unknowns(self) -> Tuple[str, ...]:
        return tuple(dedupe_preserve_order([normalize_token(x) for x in self.unknowns]))

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> 'SelectionRequest':
        return cls(
            request_id=str(data['request_id']),
            schema_version=int(data['schema_version']),
            capabilities=tuple(dedupe_preserve_order([normalize_token(x) for x in data.get('capabilities', [])])),
            requirements=tuple(Requirement.from_dict(x) for x in data.get('requirements', [])),
            constraints=dict(data.get('constraints', {}) or {}),
            explicit_decisions=dict(data.get('explicit_decisions', {}) or {}),
            unknowns=tuple(dedupe_preserve_order([normalize_token(x) for x in data.get('unknowns', [])])),
            excluded_patterns=tuple(dedupe_preserve_order([str(x) for x in data.get('excluded_patterns', [])])),
            preferred_patterns=tuple(dedupe_preserve_order([str(x) for x in data.get('preferred_patterns', [])])),
            provenance=RequestProvenance.from_dict(data['provenance']) if data.get('provenance') else None,
        )

    def to_dict(self) -> Dict[str, Any]:
        out = {
            'request_id': self.request_id,
            'schema_version': self.schema_version,
            'capabilities': list(self.capabilities),
            'requirements': [r.to_dict() for r in self.requirements],
        }
        if self.constraints:
            out['constraints'] = self.constraints
        if self.explicit_decisions:
            out['explicit_decisions'] = self.explicit_decisions
        if self.unknowns:
            out['unknowns'] = list(self.unknowns)
        if self.excluded_patterns:
            out['excluded_patterns'] = list(self.excluded_patterns)
        if self.preferred_patterns:
            out['preferred_patterns'] = list(self.preferred_patterns)
        if self.provenance is not None:
            out['provenance'] = self.provenance.to_dict()
        return out


@dataclass(frozen=True)
class SpecificationRef:
    relative_path: str
    revision: str
    digest: str

    def to_dict(self) -> Dict[str, Any]:
        return {'relative_path': self.relative_path, 'revision': self.revision, 'digest': self.digest}


@dataclass(frozen=True)
class RequirementMapping:
    requirement_id: str
    source_locator: str
    extracted_capabilities: Tuple[str, ...]

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> 'RequirementMapping':
        return cls(
            requirement_id=str(data['requirement_id']),
            source_locator=str(data['source_locator']),
            extracted_capabilities=tuple(dedupe_preserve_order([normalize_token(x) for x in data.get('extracted_capabilities', [])])),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            'requirement_id': self.requirement_id,
            'source_locator': self.source_locator,
            'extracted_capabilities': list(self.extracted_capabilities),
        }


@dataclass(frozen=True)
class RequestProvenance:
    specification_ref: SpecificationRef
    requirement_mappings: Tuple[RequirementMapping, ...]
    extraction_mode: str
    human_verified: bool
    scope_expansion_detected: bool

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> 'RequestProvenance':
        spec = data['specification_ref']
        return cls(
            specification_ref=SpecificationRef(str(spec['relative_path']), str(spec['revision']), str(spec['digest'])),
            requirement_mappings=tuple(RequirementMapping.from_dict(x) for x in data.get('requirement_mappings', [])),
            extraction_mode=str(data['extraction_mode']),
            human_verified=bool(data['human_verified']),
            scope_expansion_detected=bool(data['scope_expansion_detected']),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            'specification_ref': self.specification_ref.to_dict(),
            'requirement_mappings': [x.to_dict() for x in self.requirement_mappings],
            'extraction_mode': self.extraction_mode,
            'human_verified': self.human_verified,
            'scope_expansion_detected': self.scope_expansion_detected,
        }


@dataclass(frozen=True)
class RegistryPattern:
    pattern_id: str
    title: str = ''
    category: str = ''
    version: str = ''
    maturity: str = ''
    status: str = ''
    path: str = ''
    summary: str = ''
    capabilities: Tuple[str, ...] = field(default_factory=tuple)
    selection_mode: str = 'primary'
    selection_priority: int = 100
    triggers: Tuple[str, ...] = field(default_factory=tuple)
    prerequisites: Tuple[str, ...] = field(default_factory=tuple)
    required_patterns: Tuple[str, ...] = field(default_factory=tuple)
    related_patterns: Tuple[str, ...] = field(default_factory=tuple)
    incompatible_patterns: Tuple[str, ...] = field(default_factory=tuple)
    source_ids: Tuple[str, ...] = field(default_factory=tuple)
    required_decisions: Tuple[str, ...] = field(default_factory=tuple)
    required_validation: Tuple[str, ...] = field(default_factory=tuple)
    conditional_validation: Tuple[str, ...] = field(default_factory=tuple)
    safe_defaults: Tuple[str, ...] = field(default_factory=tuple)
    composition_notes: str = ''
    body: str = ''
    frontmatter: Dict[str, Any] = field(default_factory=dict)

    @property
    def capability_set(self) -> set[str]:
        return set(self.capabilities)

    @classmethod
    def from_dicts(cls, registry_entry: Mapping[str, Any], frontmatter: Mapping[str, Any], body: str) -> 'RegistryPattern':
        merged = dict(frontmatter)
        merged.update({k: registry_entry.get(k) for k in ['path', 'summary', 'selection_mode', 'selection_priority', 'capabilities'] if k in registry_entry})
        return cls(
            pattern_id=str(frontmatter['pattern_id']),
            title=str(frontmatter.get('title', registry_entry.get('title', ''))),
            category=str(frontmatter.get('category', registry_entry.get('category', ''))),
            version=str(frontmatter.get('version', registry_entry.get('version', ''))),
            maturity=str(frontmatter.get('maturity', registry_entry.get('maturity', ''))),
            status=str(frontmatter.get('status', registry_entry.get('status', ''))),
            path=str(registry_entry.get('path', '')),
            summary=str(registry_entry.get('summary', frontmatter.get('problem', ''))),
            capabilities=tuple(dedupe_preserve_order([normalize_token(x) for x in registry_entry.get('capabilities', [])])),
            selection_mode=str(registry_entry.get('selection_mode', 'primary')),
            selection_priority=int(registry_entry.get('selection_priority', 100)),
            triggers=tuple(dedupe_preserve_order([normalize_token(x) for x in frontmatter.get('triggers', [])])),
            prerequisites=tuple(frontmatter.get('prerequisites', []) or ()),
            required_patterns=tuple(frontmatter.get('required_patterns', []) or ()),
            related_patterns=tuple(frontmatter.get('related_patterns', []) or ()),
            incompatible_patterns=tuple(frontmatter.get('incompatible_patterns', []) or ()),
            source_ids=tuple(frontmatter.get('source_ids', []) or frontmatter.get('sources', []) or ()),
            required_decisions=tuple(frontmatter.get('required_decisions', []) or ()),
            required_validation=tuple(frontmatter.get('required_validation', []) or ()),
            conditional_validation=tuple(frontmatter.get('conditional_validation', []) or ()),
            safe_defaults=tuple(frontmatter.get('safe_defaults', []) or ()),
            composition_notes=str(frontmatter.get('composition_notes', '')),
            body=body,
            frontmatter=dict(frontmatter),
        )


@dataclass(frozen=True)
class Registry:
    library_id: str
    library_version: str
    registry_version: str
    patterns: Dict[str, RegistryPattern]
    root: Path = Path('.')

    def get(self, pattern_id: str) -> Optional[RegistryPattern]:
        return self.patterns.get(pattern_id)

    def values(self) -> List[RegistryPattern]:
        return list(self.patterns.values())


@dataclass(frozen=True)
class CandidateMatch:
    pattern_id: str
    category: str
    matched_triggers: Tuple[str, ...]
    matched_capabilities: Tuple[str, ...]
    unmatched_conditions: Tuple[str, ...]
    score_components: Dict[str, int]
    candidate_status: str
    score: int
    version: str = ''

    def to_dict(self) -> Dict[str, Any]:
        return {
            'pattern_id': self.pattern_id,
            'category': self.category,
            'matched_triggers': list(self.matched_triggers),
            'matched_capabilities': list(self.matched_capabilities),
            'unmatched_conditions': list(self.unmatched_conditions),
            'score_components': dict(self.score_components),
            'candidate_status': self.candidate_status,
            'score': self.score,
            'version': self.version,
        }


@dataclass(frozen=True)
class MissingPrerequisite:
    pattern_id: str
    prerequisite: str
    reason: str
    blocking: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return {
            'pattern_id': self.pattern_id,
            'prerequisite': self.prerequisite,
            'reason': self.reason,
            'blocking': self.blocking,
        }


@dataclass(frozen=True)
class Conflict:
    patterns: Tuple[str, ...]
    reason: str
    resolution_options: Tuple[str, ...] = field(default_factory=tuple)
    blocking: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return {
            'patterns': list(self.patterns),
            'reason': self.reason,
            'resolution_options': list(self.resolution_options),
            'blocking': self.blocking,
        }


@dataclass(frozen=True)
class UnresolvedDecision:
    decision_id: str
    source_patterns: Tuple[str, ...]
    question: str
    reason: str
    options: Tuple[str, ...] = field(default_factory=tuple)
    safe_default: Any = None
    safe_default_applicable: bool = False
    blocking: bool = True
    authority_required: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return {
            'decision_id': self.decision_id,
            'source_patterns': list(self.source_patterns),
            'question': self.question,
            'reason': self.reason,
            'options': list(self.options),
            'safe_default': self.safe_default,
            'safe_default_applicable': self.safe_default_applicable,
            'blocking': self.blocking,
            'authority_required': self.authority_required,
        }


@dataclass(frozen=True)
class ValidationObligation:
    validation_id: str
    description: str
    required_by_patterns: Tuple[str, ...]
    matched_criteria: Tuple[str, ...]
    blocking: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return {
            'validation_id': self.validation_id,
            'description': self.description,
            'required_by_patterns': list(self.required_by_patterns),
            'matched_criteria': list(self.matched_criteria),
            'blocking': self.blocking,
        }


@dataclass(frozen=True)
class CoverageItem:
    criterion_id: str
    required_capabilities: Tuple[str, ...]
    matched_patterns: Tuple[str, ...]
    implementation_obligations: Tuple[str, ...]
    validation_obligations: Tuple[str, ...]
    planning_status: str
    gaps: Tuple[str, ...]

    def to_dict(self) -> Dict[str, Any]:
        return {
            'criterion_id': self.criterion_id,
            'required_capabilities': list(self.required_capabilities),
            'matched_patterns': list(self.matched_patterns),
            'implementation_obligations': list(self.implementation_obligations),
            'validation_obligations': list(self.validation_obligations),
            'planning_status': self.planning_status,
            'gaps': list(self.gaps),
        }


@dataclass(frozen=True)
class PrimaryPatternRecord:
    pattern_id: str
    version: str
    selection_reason: Tuple[str, ...]
    matched_requirements: Tuple[str, ...]
    matched_acceptance_criteria: Tuple[str, ...]

    def to_dict(self) -> Dict[str, Any]:
        return {
            'pattern_id': self.pattern_id,
            'version': self.version,
            'selection_reason': list(self.selection_reason),
            'matched_requirements': list(self.matched_requirements),
            'matched_acceptance_criteria': list(self.matched_acceptance_criteria),
        }


@dataclass(frozen=True)
class RequiredPatternRecord:
    pattern_id: str
    version: str
    required_by: Tuple[str, ...]

    def to_dict(self) -> Dict[str, Any]:
        return {
            'pattern_id': self.pattern_id,
            'version': self.version,
            'required_by': list(self.required_by),
        }


@dataclass(frozen=True)
class AuthorityRecord:
    approval_granted: bool = False
    execution_authorized: bool = False
    risk_profile_assigned: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            'approval_granted': self.approval_granted,
            'execution_authorized': self.execution_authorized,
            'risk_profile_assigned': self.risk_profile_assigned,
        }


@dataclass(frozen=True)
class SelectionReport:
    request_id: str
    schema_version: int
    library_id: str
    library_version: str
    final_status: str
    primary_patterns: Tuple[PrimaryPatternRecord, ...]
    required_patterns: Tuple[RequiredPatternRecord, ...]
    resolved_dependency_order: Tuple[str, ...]
    rejected_candidates: Tuple[CandidateMatch, ...]
    missing_prerequisites: Tuple[MissingPrerequisite, ...]
    conflicts: Tuple[Conflict, ...]
    unmatched_capabilities: Tuple[str, ...]
    unresolved_decisions: Tuple[UnresolvedDecision, ...]
    coverage: Tuple[CoverageItem, ...]
    validation_obligations: Tuple[ValidationObligation, ...]
    authority: AuthorityRecord = field(default_factory=AuthorityRecord)
    error_code: Optional[str] = None
    message: Optional[str] = None
    provenance_status: str = 'NOT_PROVIDED'
    request_provenance: Optional[RequestProvenance] = None
    selected_pattern_maturities: Dict[str, str] = field(default_factory=dict)
    selection_consumption: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            'request_id': self.request_id,
            'schema_version': self.schema_version,
            'library_id': self.library_id,
            'library_version': self.library_version,
            'final_status': self.final_status,
            'primary_patterns': [p.to_dict() for p in self.primary_patterns],
            'required_patterns': [p.to_dict() for p in self.required_patterns],
            'resolved_dependency_order': list(self.resolved_dependency_order),
            'rejected_candidates': [c.to_dict() for c in self.rejected_candidates],
            'missing_prerequisites': [m.to_dict() for m in self.missing_prerequisites],
            'conflicts': [c.to_dict() for c in self.conflicts],
            'unmatched_capabilities': list(self.unmatched_capabilities),
            'unresolved_decisions': [d.to_dict() for d in self.unresolved_decisions],
            'coverage': [c.to_dict() for c in self.coverage],
            'validation_obligations': [v.to_dict() for v in self.validation_obligations],
            'authority': self.authority.to_dict(),
            'error_code': self.error_code,
            'message': self.message,
            'provenance_status': self.provenance_status,
            'request_provenance': self.request_provenance.to_dict() if self.request_provenance else None,
            'selected_pattern_maturities': dict(self.selected_pattern_maturities),
            'selection_consumption': dict(self.selection_consumption),
        }


@dataclass(frozen=True)
class SelectionOutcome:
    request: SelectionRequest
    status: str
    exit_code: int
    report: SelectionReport
    candidates: Tuple[CandidateMatch, ...] = field(default_factory=tuple)

    @property
    def primary_patterns(self) -> Tuple[PrimaryPatternRecord, ...]:
        return self.report.primary_patterns

    @property
    def required_patterns(self) -> Tuple[RequiredPatternRecord, ...]:
        return self.report.required_patterns

    @property
    def unresolved_decisions(self) -> Tuple[UnresolvedDecision, ...]:
        return self.report.unresolved_decisions

    @property
    def validation_obligations(self) -> Tuple[ValidationObligation, ...]:
        return self.report.validation_obligations

    def to_dict(self) -> Dict[str, Any]:
        return self.report.to_dict()


class SelectionError(Exception):
    pass


class InvalidRequestError(SelectionError):
    pass


class InvalidRegistryError(SelectionError):
    pass


class UnsupportedSchemaError(SelectionError):
    pass


class DependencyCycleError(SelectionError):
    pass
