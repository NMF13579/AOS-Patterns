from __future__ import annotations

from pathlib import Path
from typing import List, Sequence, Tuple

from .candidate_matcher import match_candidates
from .compatibility_checker import check_compatibility
from .dependency_resolver import DependencyCycleError, MissingPatternError, expand_required_patterns
from .formats import dump_data
from .models import (
    AuthorityRecord,
    CandidateMatch,
    CoverageItem,
    InvalidRequestError,
    MissingPrerequisite,
    PrimaryPatternRecord,
    Registry,
    RequiredPatternRecord,
    SelectionOutcome,
    SelectionReport,
    SelectionRequest,
    UnresolvedDecision,
    ValidationObligation,
    dedupe_preserve_order,
    normalize_token,
)
from .registry_loader import RegistryLoaderError, load_registry, load_selection_request

STATUS_TO_EXIT = {
    'SELECTION_COMPLETE': 0,
    'SELECTION_COMPLETE_WITH_DECISIONS': 10,
    'NO_MATCH': 20,
    'MISSING_PREREQUISITE': 21,
    'PATTERN_CONFLICT': 22,
    'DEPENDENCY_CYCLE': 23,
    'INVALID_REQUEST': 30,
    'INVALID_REGISTRY': 31,
    'UNSUPPORTED_SCHEMA': 32,
    'HUMAN_REVIEW_REQUIRED': 40,
    'UNKNOWN_BLOCKED': 50,
}


def _slug(text: str) -> str:
    return normalize_token(text)


def _criterion_matches(pattern_caps: Sequence[str], criterion_caps: Sequence[str]) -> bool:
    return bool(set(pattern_caps) & set(criterion_caps))


def _request_has(request: SelectionRequest, *caps: str) -> bool:
    normalized = set(request.normalized_capabilities)
    return any(_slug(cap) in normalized for cap in caps)


def _prerequisite_satisfied(request: SelectionRequest, registry: Registry, selected: Sequence[str], pattern_id: str, prereq: str) -> bool:
    if prereq.startswith('decision:'):
        key = prereq.partition(':')[2]
        return (bool(key) and request.explicit_decisions.get(key) is True
                and normalize_token(key) not in request.normalized_unknowns)
    low = prereq.lower()
    caps = set(request.normalized_capabilities)
    channels = {str(x).lower() for x in request.constraints.get('delivery_channels', [])}
    selected_capabilities = set()
    for pid in selected:
        selected_capabilities.update(registry.patterns[pid].capabilities)

    if pattern_id == 'SOL-IDENTITY-PASSWORD-RECOVERY':
        return 'password_recovery' in caps
    if pattern_id == 'SOL-IDENTITY-SESSION-MANAGEMENT':
        return bool(request.constraints.get('persistent_sessions')) or 'password_authentication' in caps or 'password_recovery' in caps
    if pattern_id == 'SOL-MESSAGING-TRANSACTIONAL':
        return any(x in caps for x in {'transactional_messaging', 'transactional_email', 'payment_confirmation', 'email_delivery'}) or 'email' in channels
    if pattern_id == 'SOL-MESSAGING-BULK':
        return any(x in caps for x in {'bulk_messaging', 'subscription_management'})
    if pattern_id == 'SOL-CROSS-RATE-LIMITING':
        return bool(request.constraints.get('application_type')) or any(x in caps for x in {'rate_limiting', 'password_authentication', 'password_recovery', 'bulk_messaging'})
    if pattern_id == 'SOL-CROSS-AUDIT-LOGGING':
        return bool(request.constraints.get('audit_required')) or 'audit_logging' in caps
    if pattern_id == 'SOL-CROSS-IDEMPOTENCY':
        return any(x in caps for x in {'idempotency', 'password_recovery', 'transactional_messaging', 'bulk_messaging'})
    if pattern_id == 'SOL-CROSS-RETRY':
        return any(x in caps for x in {'retry', 'transactional_messaging', 'bulk_messaging', 'password_recovery'})

    keyword_rules = [
        ('audit', bool(request.constraints.get('audit_required')) or 'audit_logging' in selected_capabilities),
        ('rate limit', bool(request.constraints.get('application_type')) or 'rate_limiting' in selected_capabilities),
        ('transactional', 'transactional_messaging' in caps or 'transactional_email' in caps or 'payment_confirmation' in caps or 'email' in channels),
        ('session', bool(request.constraints.get('persistent_sessions')) or 'session_management' in selected_capabilities),
        ('password', 'password_authentication' in caps or 'password_recovery' in caps),
        ('email', 'email' in channels or 'email_delivery' in caps),
        ('retry', 'retry' in selected_capabilities),
        ('idempot', 'idempotency' in selected_capabilities),
    ]
    for needle, ok in keyword_rules:
        if needle in low and ok:
            return True
    return False


def _validate_prerequisites(request: SelectionRequest, registry: Registry, selected: Sequence[str], strict_ids: set[str]) -> List[MissingPrerequisite]:
    missing: List[MissingPrerequisite] = []
    for pid in selected:
        pattern = registry.patterns[pid]
        for prereq in pattern.prerequisites:
            if pid in strict_ids and not prereq.startswith('decision:'):
                key = f'{pid}:{_slug(prereq)}'
                satisfied = request.explicit_decisions.get(key) is True and _slug(key) not in request.normalized_unknowns
            else:
                satisfied = _prerequisite_satisfied(request, registry, selected, pid, prereq)
            if satisfied:
                continue
            missing.append(MissingPrerequisite(pid, prereq, 'required prerequisite not satisfied', True))
    return missing


def _build_unresolved_decisions(request: SelectionRequest, registry: Registry, selected: Sequence[str]) -> List[UnresolvedDecision]:
    out: List[UnresolvedDecision] = []
    seen = set()

    if request.provenance is None:
        seen.add('selection_request_provenance_not_provided')
        out.append(UnresolvedDecision('selection_request_provenance_not_provided', tuple(selected), 'selection request provenance not provided', 'selection provenance required for consuming-project review', tuple(), None, False, False, True))

    for unk in request.normalized_unknowns:
        if unk in seen:
            continue
        seen.add(unk)
        out.append(UnresolvedDecision(unk, tuple(selected), unk.replace('_', ' '), 'user marked unknown', tuple(), None, False, True, True))

    for pid in selected:
        pattern = registry.patterns[pid]
        for dec in pattern.required_decisions:
            dec_id = _slug(dec)
            if dec_id in seen:
                continue
            seen.add(dec_id)
            safe_default = None
            safe_applicable = False
            for sd in pattern.safe_defaults:
                if _slug(dec).replace('_', '') in _slug(sd).replace('_', '') or _slug(sd).replace('_', '') in _slug(dec).replace('_', ''):
                    safe_default = sd
                    safe_applicable = True
                    break
            out.append(UnresolvedDecision(dec_id, (pid,), dec, 'required decision from selected pattern', tuple(), safe_default, safe_applicable, not safe_applicable, True))
    return out


def _validate_request_shape(request: SelectionRequest) -> None:
    if request.schema_version != 1:
        raise InvalidRequestError('unsupported request schema version')
    criterion_ids = [c.criterion_id for req in request.requirements for c in req.acceptance_criteria]
    if len(criterion_ids) != len(set(criterion_ids)) or any(not cid.strip() for cid in criterion_ids):
        raise InvalidRequestError('criterion identifiers must be unique and nonempty')
    if not request.request_id or not request.capabilities or not request.requirements:
        raise InvalidRequestError('empty request')


def _choose_primary_patterns(request: SelectionRequest, registry: Registry, candidates: List[CandidateMatch]) -> Tuple[List[PrimaryPatternRecord], List[str]]:
    candidate_by_id = {c.pattern_id: c for c in candidates if registry.patterns[c.pattern_id].selection_mode == 'primary' and c.candidate_status == 'eligible'}
    cross_candidates = [c for c in candidates if registry.patterns[c.pattern_id].selection_mode == 'cross_cutting' and c.candidate_status == 'eligible']
    selected_ids: List[str] = []
    by_pattern = {}

    for requirement in request.requirements:
        for criterion in requirement.acceptance_criteria:
            best: List[CandidateMatch] = []
            best_score = None
            for candidate in candidate_by_id.values():
                pattern = registry.patterns[candidate.pattern_id]
                if not _criterion_matches(pattern.capabilities, criterion.capabilities):
                    continue
                score = len(set(pattern.capabilities) & set(criterion.capabilities)) * 100
                score += len(set(pattern.capabilities) & set(request.normalized_capabilities)) * 10
                score += 5 if candidate.pattern_id in request.preferred_patterns else 0
                if best_score is None or score > best_score:
                    best = [candidate]
                    best_score = score
                elif score == best_score:
                    best.append(candidate)
            chosen_patterns = []
            if best:
                best.sort(key=lambda c: (-c.score, c.category, c.pattern_id))
                if len(best) > 1 and best[0].score == best[1].score:
                    raise InvalidRequestError('ambiguous primary patterns')
                chosen_patterns.append(best[0])
            covered = {cap for candidate in chosen_patterns for cap in registry.patterns[candidate.pattern_id].capabilities}
            # Select a cross-cutting root only for an explicitly requested criterion not covered by its primary.
            for cap in criterion.capabilities:
                if cap in covered:
                    continue
                matches = [c for c in cross_candidates if cap in registry.patterns[c.pattern_id].capabilities]
                if not matches:
                    continue
                matches.sort(key=lambda c: (-c.score, c.category, c.pattern_id))
                if len(matches) > 1 and matches[0].score == matches[1].score:
                    raise InvalidRequestError('ambiguous cross-cutting patterns')
                chosen_patterns.append(matches[0])
                covered.update(registry.patterns[matches[0].pattern_id].capabilities)
            for chosen in chosen_patterns:
                if chosen.pattern_id not in selected_ids:
                    selected_ids.append(chosen.pattern_id)
                refs = by_pattern.setdefault(chosen.pattern_id, ([], []))
                refs[0].append(requirement.requirement_id)
                refs[1].append(criterion.criterion_id)

    if not selected_ids:
        raise InvalidRequestError('no match')

    records: List[PrimaryPatternRecord] = []
    for pid in selected_ids:
        pattern = registry.patterns[pid]
        reasons = [f'matched capability {cap}' for cap in request.normalized_capabilities if cap in set(pattern.capabilities)]
        req_ids, criterion_ids = by_pattern[pid]
        records.append(PrimaryPatternRecord(
            pid, pattern.version, tuple(dedupe_preserve_order(reasons)),
            tuple(dedupe_preserve_order(req_ids)), tuple(dedupe_preserve_order(criterion_ids)),
        ))
    return records, selected_ids


def _build_required_records(registry: Registry, resolution_order, primary_ids: Sequence[str]) -> List[RequiredPatternRecord]:
    primary_set = set(primary_ids)
    records: List[RequiredPatternRecord] = []
    for dep in resolution_order:
        pattern_id = dep.pattern_id
        if pattern_id in primary_set:
            continue
        pattern = registry.patterns[pattern_id]
        records.append(RequiredPatternRecord(pattern_id, pattern.version, tuple(dep.required_by)))
    return records


def _build_validation_obligations(registry: Registry, selected: Sequence[str],
                                  primary: Sequence[PrimaryPatternRecord],
                                  request: SelectionRequest) -> List[ValidationObligation]:
    # Only propagate a criterion down the dependency tree of its own primary.
    refs = {pid: [] for pid in selected}
    for record in primary:
        for dep in expand_required_patterns([record.pattern_id], registry).ordered:
            refs[dep.pattern_id].extend(record.matched_acceptance_criteria)
    # A criterion can also directly reference a selected cross-cutting component.
    for req in request.requirements:
        for criterion in req.acceptance_criteria:
            for pid in selected:
                if _criterion_matches(registry.patterns[pid].capabilities, criterion.capabilities):
                    refs[pid].append(criterion.criterion_id)

    out: List[ValidationObligation] = []
    used = set()
    for pid in selected:
        pattern = registry.patterns[pid]
        for blocking, items in ((True, pattern.required_validation),
                                (False, pattern.conditional_validation)):
            for item in items:
                # The same wording can have different applicability across patterns.
                base = _slug(item) or 'check'
                vid = base
                suffix = 1
                while vid in used:
                    suffix += 1
                    vid = f'{base}_{suffix}'
                used.add(vid)
                out.append(ValidationObligation(vid, item, (pid,),
                           tuple(dedupe_preserve_order(refs[pid])), blocking))
    return out


def _build_coverage(request: SelectionRequest, registry: Registry, selected: Sequence[str],
                    validation: Sequence[ValidationObligation]) -> List[CoverageItem]:
    out: List[CoverageItem] = []
    for requirement in request.requirements:
        for criterion in requirement.acceptance_criteria:
            matched = tuple(pid for pid in selected
                            if _criterion_matches(registry.patterns[pid].capabilities, criterion.capabilities))
            covered = {cap for pid in matched for cap in registry.patterns[pid].capabilities}
            gaps = tuple(cap for cap in criterion.capabilities if cap not in covered)
            checks = tuple(v.validation_id for v in validation if criterion.criterion_id in v.matched_criteria)
            status = 'UNPLANNED' if not matched else ('PARTIALLY_PLANNED' if gaps else 'PLANNED')
            out.append(CoverageItem(criterion.criterion_id, tuple(criterion.capabilities),
                                    matched, matched, checks, status, gaps))
    return out


def select(request: SelectionRequest, registry: Registry) -> SelectionOutcome:
    try:
        _validate_request_shape(request)
    except InvalidRequestError as exc:
        message = str(exc)
        error_code = 'EMPTY_REQUEST' if message == 'empty request' else 'INVALID_REQUEST'
        report = SelectionReport(
            request.request_id, request.schema_version, registry.library_id, registry.library_version,
            'INVALID_REQUEST', tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(),
            tuple(), tuple(), tuple(), AuthorityRecord(), error_code, message,
            'PROVIDED' if request.provenance else 'NOT_PROVIDED', request.provenance, {}, {},
        )
        return SelectionOutcome(request, 'INVALID_REQUEST', STATUS_TO_EXIT['INVALID_REQUEST'], report)

    candidates = match_candidates(request, registry)
    try:
        primary_records, primary_ids = _choose_primary_patterns(request, registry, candidates)
    except InvalidRequestError as exc:
        status = 'NO_MATCH' if 'no match' in str(exc).lower() else 'HUMAN_REVIEW_REQUIRED'
        report = SelectionReport(request.request_id, request.schema_version, registry.library_id, registry.library_version, status, tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(sorted(set(request.normalized_capabilities))), tuple(), tuple(), tuple(), AuthorityRecord(), None, None, 'PROVIDED' if request.provenance else 'NOT_PROVIDED', request.provenance, {}, {})
        return SelectionOutcome(request, status, STATUS_TO_EXIT[status], report, tuple(candidates))

    try:
        resolution = expand_required_patterns(primary_ids, registry)
    except DependencyCycleError:
        report = SelectionReport(request.request_id, request.schema_version, registry.library_id, registry.library_version, 'DEPENDENCY_CYCLE', tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), AuthorityRecord(), None, None, 'PROVIDED' if request.provenance else 'NOT_PROVIDED', request.provenance, {}, {})
        return SelectionOutcome(request, 'DEPENDENCY_CYCLE', STATUS_TO_EXIT['DEPENDENCY_CYCLE'], report, tuple(candidates))
    except MissingPatternError:
        report = SelectionReport(request.request_id, request.schema_version, registry.library_id, registry.library_version, 'INVALID_REGISTRY', tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), tuple(), AuthorityRecord(), None, None, 'PROVIDED' if request.provenance else 'NOT_PROVIDED', request.provenance, {}, {})
        return SelectionOutcome(request, 'INVALID_REGISTRY', STATUS_TO_EXIT['INVALID_REGISTRY'], report, tuple(candidates))

    selected_ids = list(primary_ids) + [dep.pattern_id for dep in resolution.ordered if dep.pattern_id not in primary_ids]
    direct_cross = [pid for pid in primary_ids if registry.patterns[pid].selection_mode == 'cross_cutting']
    strict_ids = {dep.pattern_id for dep in expand_required_patterns(direct_cross, registry).ordered}
    missing_prereqs = _validate_prerequisites(request, registry, selected_ids, strict_ids)
    conflicts = check_compatibility(selected_ids, registry, request.excluded_patterns)
    unresolved = _build_unresolved_decisions(request, registry, selected_ids)
    validation = _build_validation_obligations(registry, selected_ids, primary_records, request)
    coverage = _build_coverage(request, registry, selected_ids, validation)
    required_records = _build_required_records(registry, resolution.ordered, primary_ids)
    unmatched_caps = tuple(sorted(set(request.normalized_capabilities) - {cap for pid in selected_ids for cap in registry.patterns[pid].capabilities}))

    final_status = 'SELECTION_COMPLETE_WITH_DECISIONS' if unresolved else 'SELECTION_COMPLETE'
    selected_pattern_maturities = {pid: registry.patterns[pid].maturity for pid in selected_ids}
    any_draft = any(value == 'DRAFT' for value in selected_pattern_maturities.values())
    selection_consumption = {
        'planning_action': 'DRAFT_TASK_GRAPH_ONLY' if any_draft else 'ADVISORY_ONLY',
        'execution_action': 'NOT_AUTHORIZED',
        'human_review_required': True if any_draft or unresolved else False,
    }
    if conflicts:
        final_status = 'PATTERN_CONFLICT'
    elif missing_prereqs:
        final_status = 'MISSING_PREREQUISITE'
    elif not primary_ids:
        final_status = 'NO_MATCH'

    report = SelectionReport(
        request_id=request.request_id,
        schema_version=1,
        library_id=registry.library_id,
        library_version=registry.library_version,
        final_status=final_status,
        primary_patterns=tuple(primary_records),
        required_patterns=tuple(required_records),
        resolved_dependency_order=tuple(dep.pattern_id for dep in resolution.ordered),
        rejected_candidates=tuple(c for c in candidates if c.pattern_id not in selected_ids),
        missing_prerequisites=tuple(missing_prereqs),
        conflicts=tuple(conflicts),
        unmatched_capabilities=unmatched_caps,
        unresolved_decisions=tuple(unresolved),
        coverage=tuple(coverage),
        validation_obligations=tuple(validation),
        authority=AuthorityRecord(),
        provenance_status='PROVIDED' if request.provenance else 'NOT_PROVIDED',
        request_provenance=request.provenance,
        selected_pattern_maturities=selected_pattern_maturities,
        selection_consumption=selection_consumption,
    )
    return SelectionOutcome(request, final_status, STATUS_TO_EXIT.get(final_status, 50), report, tuple(candidates))


def select_from_paths(request_path: str | Path, registry_path: str | Path) -> SelectionOutcome:
    request = load_selection_request(request_path)
    registry = load_registry(registry_path)
    return select(request, registry)


def render_report(outcome: SelectionOutcome, json_mode: bool = False, pretty: bool = False) -> str:
    return dump_data(outcome.to_dict(), json_mode=json_mode, pretty=pretty)
