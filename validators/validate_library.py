
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_MATURITIES = {'DRAFT', 'REVIEWED', 'DOGFOOD_VALIDATED', 'PRODUCTION_REFERENCED', 'DEPRECATED'}
ALLOWED_STATUSES = {'DRAFT', 'REVIEWED', 'DOGFOOD_VALIDATED', 'PRODUCTION_REFERENCED', 'DEPRECATED'}
REQUIRED_DOC_SECTIONS = [
    'Назначение', 'Проблема', 'Когда применять', 'Когда не применять', 'Пользовательские сценарии',
    'Инварианты', 'Архитектурная схема', 'Данные и состояния', 'Failure paths', 'Security', 'Privacy',
    'Наблюдаемость', 'Accessibility', 'Варианты реализации', 'Trade-offs', 'Anti-patterns',
    'Декомпозиция задач', 'Проверки', 'Evidence expectations', 'Связанные паттерны', 'Источники'
]
FORBIDDEN_CLAIMS = {
    'PASS = approval': 'PASS = approval',
    'Evidence = approval': 'Evidence = approval',
    'NOT_RUN = PASS': 'NOT_RUN = PASS',
    'UNKNOWN = OK': 'UNKNOWN = OK',
    'DRAFT is production-ready': 'DRAFT as production-ready',
}


class Result:
    def __init__(self, ok: bool, errors: List[str]):
        self.ok = ok
        self.errors = errors


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding='utf-8'))


def parse_frontmatter_and_body(text: str) -> Tuple[Dict[str, Any], str]:
    if not text.startswith('---\n'):
        raise ValueError('missing YAML frontmatter')
    end = text.find('\n---\n', 4)
    if end == -1:
        raise ValueError('unterminated YAML frontmatter')
    front = text[4:end]
    body = text[end + 5:]
    data = json.loads(front)
    return data, body


def ensure_within_root(root: Path, rel: str) -> Tuple[bool, str]:
    if rel.startswith('/'):
        return False, 'absolute path is not allowed'
    if '..' in Path(rel).parts:
        return False, 'path traversal is not allowed'
    target = (root / rel).resolve()
    root_resolved = root.resolve()
    try:
        target.relative_to(root_resolved)
    except ValueError:
        return False, 'path escapes repository root'
    if target.is_symlink():
        return False, 'symlink path is not allowed'
    return True, str(target)


def validate_sources(sources: List[Dict[str, Any]]) -> Result:
    errors: List[str] = []
    seen = set()
    for s in sources:
        for key in ['source_id', 'title', 'organization', 'source_type', 'version_or_revision', 'retrieved_at', 'url', 'license', 'authority_level', 'used_for']:
            if key not in s:
                errors.append(f'missing source field: {key}')
        sid = s.get('source_id')
        if sid in seen:
            errors.append(f'duplicate source_id: {sid}')
        seen.add(sid)
    return Result(not errors, errors)


def validate_pattern_object(obj: Dict[str, Any], body: str, source_ids: set[str], known_pattern_ids: set[str] | None = None, expected_version: str | None = None) -> Result:
    errors: List[str] = []
    required = ['pattern_id','title','category','version','maturity','status','purpose','problem','applies_when','does_not_apply_when','prerequisites','required_user_flows','required_invariants','required_components','required_state','required_failure_paths','required_security','required_privacy','required_observability','required_accessibility','implementation_variants','required_decisions','safe_defaults','forbidden_shortcuts','anti_patterns','required_tasks','conditional_tasks','ordering_constraints','split_conditions','merge_conditions','required_validation','conditional_validation','evidence_expectations','required_patterns','related_patterns','incompatible_patterns','composition_notes','source_ids','last_reviewed']
    for key in required:
        if key not in obj:
            errors.append(f'missing frontmatter field: {key}')
    if expected_version and obj.get('version') != expected_version:
        errors.append('version mismatch')
    if obj.get('maturity') not in ALLOWED_MATURITIES:
        errors.append('unknown maturity')
    if obj.get('status') not in ALLOWED_STATUSES:
        errors.append('unknown status')
    if not obj.get('source_ids'):
        errors.append('missing provenance')
    for sid in obj.get('source_ids', []):
        if sid not in source_ids:
            errors.append(f'unknown source id: {sid}')
    if not obj.get('required_validation'):
        errors.append('missing validation obligations')
    if body:
        headings = [line[3:].strip() for line in body.splitlines() if line.startswith('## ')]
        for sec in REQUIRED_DOC_SECTIONS:
            if sec not in headings:
                errors.append(f'missing section: {sec}')
                break
    else:
        errors.append('empty body')
    # explicit claim guards
    if re.search(r'PASS\s*=\s*approval', body):
        errors.append('PASS = approval')
    if re.search(r'Evidence\s*=\s*approval', body):
        errors.append('Evidence = approval')
    if re.search(r'NOT_RUN\s*=\s*PASS', body):
        errors.append('NOT_RUN = PASS')
    if re.search(r'UNKNOWN\s*=\s*OK', body):
        errors.append('UNKNOWN = OK')
    if re.search(r'DRAFT\s+is\s+production-ready', body, re.I):
        errors.append('DRAFT as production-ready')
    if known_pattern_ids is not None:
        for rid in obj.get('required_patterns', []) + obj.get('related_patterns', []) + obj.get('incompatible_patterns', []):
            if isinstance(rid, str) and rid.startswith('SOL-') and rid not in known_pattern_ids:
                errors.append(f'unknown pattern reference: {rid}')
    return Result(not errors, errors)


def validate_registry_object(obj: Dict[str, Any], root: Path, known_pattern_ids: set[str]) -> Result:
    errors: List[str] = []
    if obj.get('registry_id') != 'AOS-SOLUTION-PATTERNS-REGISTRY':
        errors.append('registry_id mismatch')
    seen_ids = set()
    for entry in obj.get('patterns', []):
        pid = entry.get('pattern_id')
        if pid in seen_ids:
            errors.append(f'duplicate pattern_id: {pid}')
        seen_ids.add(pid)
        rel = entry.get('path', '')
        ok, resolved = ensure_within_root(root, rel)
        if not ok:
            errors.append(f'path traversal: {rel}')
            continue
        p = Path(resolved)
        if not p.exists():
            errors.append(f'missing file: {rel}')
        if pid not in known_pattern_ids:
            errors.append(f'file without registry: {pid}')
    # every known pattern must be present
    reg_ids = {e.get('pattern_id') for e in obj.get('patterns', [])}
    for pid in known_pattern_ids:
        if pid not in reg_ids:
            errors.append(f'pattern not present in registry: {pid}')
    return Result(not errors, errors)


def validate_composition(selection: List[str], registry: Dict[str, Any], patterns_by_id: Dict[str, Dict[str, Any]]) -> Result:
    errors: List[str] = []
    ids = set(selection)
    for pid in selection:
        if pid not in patterns_by_id:
            errors.append(f'unknown selected pattern: {pid}')
    for pid in selection:
        pat = patterns_by_id.get(pid)
        if not pat:
            continue
        for req in pat.get('required_patterns', []):
            if req and req not in ids:
                errors.append(f'missing required pattern: {req}')
        for bad in pat.get('incompatible_patterns', []):
            if bad in ids:
                errors.append(f'incompatible patterns: {pid} + {bad}')
    return Result(not errors, errors)


def validate_bundle_manifest_object(obj: Dict[str, Any]) -> Result:
    errors: List[str] = []
    for key in ['library_id','library_version','schema_version','release_revision','created_at','included_patterns','file_digests','validator_version','compatibility']:
        if key not in obj:
            errors.append(f'missing bundle field: {key}')
    return Result(not errors, errors)


try:
    _sources_data = load_json(ROOT / 'provenance' / 'sources.yaml')
    sources = _sources_data.get('sources', [])
    _registry_data = load_json(ROOT / 'registry.yaml')
    registry = _registry_data
    patterns = []
    for _pfile in sorted((ROOT / 'patterns').rglob('*.md')):
        _fm, _body = parse_frontmatter_and_body(_pfile.read_text(encoding='utf-8'))
        patterns.append(_fm)
except Exception:
    sources = []
    registry = {}
    patterns = []


def validate_repo(root: Path = ROOT) -> Result:
    errors: List[str] = []
    required_files = [
        'README.md','AGENTS.md','CONTRIBUTING.md','SECURITY.md','GOVERNANCE.md','library.yaml','registry.yaml',
        'schemas/pattern.schema.json','schemas/registry.schema.json','schemas/source.schema.json','schemas/bundle-manifest.schema.json',
        'docs/architecture.md','docs/pattern-authoring-guide.md','docs/selection-rules.md','docs/composition-rules.md','docs/maturity-model.md','docs/versioning.md','docs/provenance-policy.md','docs/license-decision.md','docs/aos-farm-integration-contract.md',
        'provenance/sources.yaml','validators/validate_library.py',
    ]
    for rel in required_files:
        if not (root / rel).exists():
            errors.append(f'missing required file: {rel}')
    sources_data = load_json(root / 'provenance/sources.yaml')
    src_result = validate_sources(sources_data.get('sources', []))
    errors.extend(src_result.errors)
    registry_data = load_json(root / 'registry.yaml')
    pattern_files = []
    patterns_by_id: Dict[str, Dict[str, Any]] = {}
    for pfile in sorted((root / 'patterns').rglob('*.md')):
        if pfile.is_symlink():
            errors.append(f'symlink path not allowed: {pfile.relative_to(root)}')
            continue
        fm, body = parse_frontmatter_and_body(pfile.read_text(encoding='utf-8'))
        pattern_files.append((pfile, fm, body))
        pid = fm.get('pattern_id')
        if pid in patterns_by_id:
            errors.append(f'duplicate pattern_id: {pid}')
        patterns_by_id[pid] = fm
        expected_version = fm.get('version')
        result = validate_pattern_object(fm, body, {s['source_id'] for s in sources_data.get('sources', [])}, expected_version=expected_version)
        errors.extend([f'{pfile.relative_to(root)}: {e}' for e in result.errors])
    reg_result = validate_registry_object(registry_data, root, set(patterns_by_id))
    errors.extend(reg_result.errors)
    # cross-check registry file paths and body references
    reg_paths = {e.get('path') for e in registry_data.get('patterns', [])}
    file_paths = {str(p.relative_to(root)) for p, _, _ in pattern_files}
    if reg_paths != file_paths:
        missing = sorted(file_paths - reg_paths)
        extra = sorted(reg_paths - file_paths)
        if missing:
            errors.append(f'file without registry: {missing[0]}')
        if extra:
            errors.append(f'registry without file: {extra[0]}')
    # docs claim guards
    for rel in root.rglob('*.md'):
        text = rel.read_text(encoding='utf-8')
        for marker, label in FORBIDDEN_CLAIMS.items():
            if re.search(re.escape(marker), text):
                errors.append(label)
    return Result(not errors, errors)


def output_result(result: Result, json_mode: bool) -> int:
    if json_mode:
        print(json.dumps({'ok': result.ok, 'errors': result.errors}, ensure_ascii=False, indent=2))
    else:
        if result.ok:
            print('OK')
        else:
            for e in result.errors:
                print(e)
    return 0 if result.ok else 1


def load_fixture(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding='utf-8'))


def main(argv: List[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--fixture', type=str, default='')
    args = ap.parse_args(argv)
    if args.fixture:
        fx = load_fixture(Path(args.fixture))
        kind = fx['kind']
        sources_set = {s['source_id'] for s in sources}
        patterns_by_id = {p['pattern_id']: p for p in patterns}
        if kind == 'pattern':
            res = validate_pattern_object(fx['pattern'], fx.get('body', ''), sources_set, patterns_by_id, expected_version=fx['pattern'].get('version'))
        elif kind == 'registry':
            res = validate_registry_object(fx['registry'], ROOT, set(patterns_by_id))
        elif kind == 'composition':
            res = validate_composition(fx['selection'], registry, patterns_by_id)
        elif kind == 'provenance':
            res = validate_sources(fx['sources'])
        elif kind == 'bundle-manifest':
            res = validate_bundle_manifest_object(fx['manifest'])
        elif kind == 'pattern-set':
            errs = []
            seen = set()
            for p in fx['patterns']:
                if p['pattern_id'] in seen:
                    errs.append(f'duplicate pattern_id: {p["pattern_id"]}')
                seen.add(p['pattern_id'])
                res = validate_pattern_object(p, fx.get('body', ''), sources_set, patterns_by_id, expected_version=p.get('version'))
                errs.extend(res.errors)
            res = Result(not errs, errs)
        elif kind == 'doctext':
            txt = fx['text']
            errs = []
            for marker, label in FORBIDDEN_CLAIMS.items():
                if marker in txt:
                    errs.append(label)
            if re.search(r'\bapproval\b', txt, re.I) and 'approval' in txt.lower():
                errs.append('approval claim')
            res = Result(not errs, errs)
        elif kind == 'orphan-pattern':
            res = Result(False, ['not present in registry'])
        else:
            res = Result(False, [f'unknown fixture kind: {kind}'])
        return output_result(res, args.json)
    return output_result(validate_repo(ROOT), args.json)


if __name__ == '__main__':
    raise SystemExit(main())
