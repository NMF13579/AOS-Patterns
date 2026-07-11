from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

from .models import CandidateMatch, Registry, SelectionRequest, dedupe_preserve_order, normalize_token


@dataclass(frozen=True)
class MatchContext:
    request_capabilities: Tuple[str, ...]
    criterion_capabilities: Tuple[str, ...]
    decision_tokens: Tuple[str, ...]
    preferred_patterns: Tuple[str, ...]
    excluded_patterns: Tuple[str, ...]

    @property
    def all_tokens(self) -> set[str]:
        return set(self.request_capabilities) | set(self.criterion_capabilities) | set(self.decision_tokens)



def _decision_tokens(request: SelectionRequest) -> Tuple[str, ...]:
    tokens: List[str] = []
    for k, v in request.explicit_decisions.items():
        tokens.append(normalize_token(k))
        if isinstance(v, str):
            tokens.append(normalize_token(v))
        elif isinstance(v, (list, tuple, set)):
            tokens.extend(normalize_token(str(x)) for x in v)
        else:
            tokens.append(normalize_token(str(v)))
    return tuple(dedupe_preserve_order(tokens))



def build_match_context(request: SelectionRequest) -> MatchContext:
    crit_caps = []
    for req in request.requirements:
        for crit in req.acceptance_criteria:
            crit_caps.extend(crit.capabilities)
    return MatchContext(
        request_capabilities=request.normalized_capabilities,
        criterion_capabilities=tuple(dedupe_preserve_order(crit_caps)),
        decision_tokens=_decision_tokens(request),
        preferred_patterns=request.preferred_patterns,
        excluded_patterns=request.excluded_patterns,
    )



def match_candidates(request: SelectionRequest, registry: Registry) -> List[CandidateMatch]:
    ctx = build_match_context(request)
    out: List[CandidateMatch] = []
    for pattern in registry.values():
        pattern_tokens = set(pattern.capabilities) | set(pattern.triggers)
        matched_caps = sorted(pattern_tokens & ctx.all_tokens)
        matched_triggers = sorted(set(pattern.triggers) & ctx.all_tokens)
        unmatched = sorted(set(request.normalized_capabilities) - set(matched_caps))
        score_components = {
            'capabilities': len(set(pattern.capabilities) & ctx.all_tokens),
            'triggers': len(set(pattern.triggers) & ctx.all_tokens),
            'preferred': 5 if pattern.pattern_id in ctx.preferred_patterns else 0,
            'excluded': -100 if pattern.pattern_id in ctx.excluded_patterns else 0,
        }
        score = sum(score_components.values())
        status = 'eligible' if score > -100 and pattern.pattern_id not in ctx.excluded_patterns else 'excluded'
        out.append(CandidateMatch(
            pattern_id=pattern.pattern_id,
            category=pattern.category,
            matched_triggers=tuple(matched_triggers),
            matched_capabilities=tuple(matched_caps),
            unmatched_conditions=tuple(unmatched),
            score_components=score_components,
            candidate_status=status,
            score=score,
            version=pattern.version,
        ))
    return sorted(out, key=lambda x: (-x.score, x.category, x.pattern_id))
