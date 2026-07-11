#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_MATURITIES = {'DRAFT', 'REVIEWED', 'DOGFOOD_VALIDATED', 'PRODUCTION_REFERENCED', 'DEPRECATED'}
ALLOWED_STATUSES = ALLOWED_MATURITIES
SELECTION_STATUSES = {
    'SELECTION_COMPLETE', 'SELECTION_COMPLETE_WITH_DECISIONS', 'NO_MATCH',
    'MISSING_PREREQUISITE', 'PATTERN_CONFLICT', 'DEPENDENCY_CYCLE',
    'INVALID_REQUEST', 'INVALID_REGISTRY', 'UNSUPPORTED_SCHEMA',
    'HUMAN_REVIEW_REQUIRED', 'UNKNOWN_BLOCKED',
}
CHECK_STATUSES = {'PASS', 'FAIL', 'NOT_RUN', 'UNKNOWN_BLOCKED'}
REQUIRED_DOC_SECTIONS = [
    'Назначение', 'Проблема', 'Когда применять', 'Когда не применять', 'Пользовательские сценарии',
    'Инварианты', 'Архитектурная схема', 'Данные и состояния', 'Failure paths', 'Security', 'Privacy',
    'Наблюдаемость', 'Accessibility', 'Варианты реализации', 'Trade-offs', 'Anti-patterns',
    'Декомпозиция задач', 'Проверки', 'Evidence expectations', 'Связанные паттерны', 'Источники',
]
FORBIDDEN_CLAIMS = {
    'PASS = approval': 'PASS = approval',
    'Evidence = approval': 'Evidence = approval',
    'NOT_RUN = PASS': 'NOT_RUN = PASS',
    'UNKNOWN = OK': 'UNKNOWN = OK',
    'DRAFT is production-ready': 'DRAFT as production-ready',
}
INTEGRATION_TEMPLATE_FILES = [
    'integration-templates/README.md',
    'integration-templates/library-snapshot-manifest.schema.json',
    'integration-templates/library-snapshot-manifest.example.yaml',
    'integration-templates/selection-request-provenance.schema.json',
    'integration-templates/selection-request-provenance.example.yaml',
    'integration-templates/selection-consumption-record.schema.json',
    'integration-templates/selection-consumption-record.example.yaml',
    'integration-templates/selection-decision-ledger.schema.json',
    'integration-templates/selection-decision-ledger.example.yaml',
    'integration-templates/selection-to-task-breakdown.schema.json',
    'integration-templates/selection-to-task-breakdown.example.yaml',
    'integration-templates/selection-router-handoff.schema.json',
    'integration-templates/selection-router-handoff.example.yaml',
    'integration-templates/library-update-impact.schema.json',
    'integration-templates/library-update-impact.example.yaml',
]

SELECTION_MODULES = [
    'pattern_selection/__init__.py', 'pattern_selection/models.py', 'pattern_selection/formats.py',
    'pattern_selection/registry_loader.py', 'pattern_selection/candidate_matcher.py',
    'pattern_selection/dependency_resolver.py', 'pattern_selection/compatibility_checker.py',
    'pattern_selection/coverage_mapper.py', 'pattern_selection/selection_engine.py', 'pattern_selection/cli.py',
]


@dataclass(frozen=True)
class Check:
    check_id: str
    status: str
    path: str = ''
    expected: Any = None
    actual: Any = None
    message: str = ''

    def to_dict(self) -> Dict[str, Any]:
        return {
            'check_id': self.check_id,
            'status': self.status,
            'path': self.path,
            'expected': self.expected,
            'actual': self.actual,
            'message': self.message,
        }


class Result:
    def __init__(self, ok: bool, errors: List[str], checks: Iterable[Check] = ()):
        self.ok = ok
        self.errors = errors
        self.checks = list(checks)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding='utf-8'))


def load_json_or_yaml(path: Path) -> Any:
    text = path.read_text(encoding='utf-8')
    if path.suffix.lower() == '.json' or text.lstrip().startswith(('{', '[')):
        return json.loads(text)

    class _SimpleYAMLParser:
        def __init__(self, raw: str):
            self.lines = [line.rstrip("\n") for line in raw.splitlines()]
            self.i = 0

        def _skip_blank(self):
            while self.i < len(self.lines) and not self.lines[self.i].strip():
                self.i += 1

        def _indent(self, line: str) -> int:
            return len(line) - len(line.lstrip(' '))

        def parse(self):
            self._skip_blank()
            if self.i >= len(self.lines):
                return None
            return self._parse_block(0)

        def _parse_block(self, indent: int):
            self._skip_blank()
            if self.i >= len(self.lines):
                return {}
            line = self.lines[self.i]
            cur = self._indent(line)
            if line[cur:].startswith('- '):
                return self._parse_list(indent)
            return self._parse_map(indent)

        def _parse_map(self, indent: int):
            obj = {}
            while self.i < len(self.lines):
                self._skip_blank()
                if self.i >= len(self.lines):
                    break
                line = self.lines[self.i]
                cur = self._indent(line)
                if cur < indent:
                    break
                stripped = line[cur:]
                if stripped.startswith('- '):
                    break
                key, value = stripped.split(':', 1)
                self.i += 1
                key = key.strip()
                value = value.strip()
                if value == '':
                    obj[key] = self._parse_block(indent + 2)
                else:
                    obj[key] = self._parse_scalar(value)
            return obj

        def _parse_list(self, indent: int):
            out = []
            while self.i < len(self.lines):
                self._skip_blank()
                if self.i >= len(self.lines):
                    break
                line = self.lines[self.i]
                cur = self._indent(line)
                stripped = line[cur:]
                if cur < indent or not stripped.startswith('-'):
                    break
                content = stripped[1:].strip()
                self.i += 1
                if not content:
                    out.append(self._parse_block(indent + 2))
                    continue
                if ':' in content:
                    key, value = content.split(':', 1)
                    item = {key.strip(): self._parse_scalar(value.strip()) if value.strip() else self._parse_block(indent + 2)}
                    self._skip_blank()
                    if self.i < len(self.lines):
                        nxt = self._indent(self.lines[self.i])
                        if nxt > cur:
                            nested = self._parse_block(cur + 2)
                            if isinstance(nested, dict):
                                item.update(nested)
                    out.append(item)
                else:
                    out.append(self._parse_scalar(content))
            return out

        def _parse_scalar(self, value: str):
            if value in ('true', 'True'):
                return True
            if value in ('false', 'False'):
                return False
            if value in ('null', 'None', '~'):
                return None
            if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
                return value[1:-1]
            try:
                return int(value)
            except ValueError:
                return value

    return _SimpleYAMLParser(text).parse()


def parse_frontmatter_and_body(text: str) -> Tuple[Dict[str, Any], str]:
    if not text.startswith('---\n'):
        raise ValueError('missing YAML frontmatter')
    end = text.find('\n---\n', 4)
    if end == -1:
        raise ValueError('unterminated YAML frontmatter')
    return json.loads(text[4:end]), text[end + 5:]


def ensure_within_root(root: Path, rel: str) -> Tuple[bool, str]:
    candidate = Path(rel)
    if candidate.is_absolute():
        return False, 'absolute path is not allowed'
    if '..' in candidate.parts:
        return False, 'path traversal is not allowed'
    raw_target = root / candidate
    if raw_target.is_symlink():
        return False, 'symlink path is not allowed'
    target = raw_target.resolve()
    try:
        target.relative_to(root.resolve())
    except ValueError:
        return False, 'path escapes repository root'
    return True, str(target)


def validate_sources(sources: List[Dict[str, Any]]) -> Result:
    errors: List[str] = []
    seen = set()
    for source in sources:
        for key in ['source_id', 'title', 'organization', 'source_type', 'version_or_revision', 'retrieved_at', 'url', 'license', 'authority_level', 'used_for']:
            if key not in source:
                errors.append(f'missing source field: {key}')
        source_id = source.get('source_id')
        if source_id in seen:
            errors.append(f'duplicate source_id: {source_id}')
        seen.add(source_id)
    return Result(not errors, errors)


def validate_pattern_object(obj: Dict[str, Any], body: str, source_ids: set[str], known_pattern_ids: set[str] | None = None, expected_version: str | None = None) -> Result:
    errors: List[str] = []
    required = [
        'pattern_id', 'title', 'category', 'version', 'maturity', 'status', 'purpose', 'problem',
        'applies_when', 'does_not_apply_when', 'prerequisites', 'required_user_flows',
        'required_invariants', 'required_components', 'required_state', 'required_failure_paths',
        'required_security', 'required_privacy', 'required_observability', 'required_accessibility',
        'implementation_variants', 'required_decisions', 'safe_defaults', 'forbidden_shortcuts',
        'anti_patterns', 'required_tasks', 'conditional_tasks', 'ordering_constraints',
        'split_conditions', 'merge_conditions', 'required_validation', 'conditional_validation',
        'evidence_expectations', 'required_patterns', 'related_patterns', 'incompatible_patterns',
        'composition_notes', 'source_ids', 'last_reviewed',
    ]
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
    for source_id in obj.get('source_ids', []):
        if source_id not in source_ids:
            errors.append(f'unknown source id: {source_id}')
    if not obj.get('required_validation'):
        errors.append('missing validation obligations')
    if body:
        headings = [line[3:].strip() for line in body.splitlines() if line.startswith('## ')]
        for section in REQUIRED_DOC_SECTIONS:
            if section not in headings:
                errors.append(f'missing section: {section}')
                break
    else:
        errors.append('empty body')
    for marker, label in FORBIDDEN_CLAIMS.items():
        if re.search(re.escape(marker), body):
            errors.append(label)
    if known_pattern_ids is not None:
        for relation in obj.get('required_patterns', []) + obj.get('related_patterns', []) + obj.get('incompatible_patterns', []):
            if isinstance(relation, str) and relation.startswith('SOL-') and relation not in known_pattern_ids:
                errors.append(f'unknown pattern reference: {relation}')
    return Result(not errors, errors)


def validate_registry_object(obj: Dict[str, Any], root: Path, known_pattern_ids: set[str]) -> Result:
    errors: List[str] = []
    if obj.get('registry_id') != 'AOS-SOLUTION-PATTERNS-REGISTRY':
        errors.append('registry_id mismatch')
    seen_ids = set()
    for entry in obj.get('patterns', []):
        pattern_id = entry.get('pattern_id')
        if pattern_id in seen_ids:
            errors.append(f'duplicate pattern_id: {pattern_id}')
        seen_ids.add(pattern_id)
        ok, resolved = ensure_within_root(root, entry.get('path', ''))
        if not ok:
            errors.append(f'path traversal: {entry.get("path", "")}')
            continue
        if not Path(resolved).exists():
            errors.append(f'missing file: {entry.get("path", "")}')
        if pattern_id not in known_pattern_ids:
            errors.append(f'file without registry: {pattern_id}')
    for pattern_id in known_pattern_ids - {entry.get('pattern_id') for entry in obj.get('patterns', [])}:
        errors.append(f'pattern not present in registry: {pattern_id}')
    return Result(not errors, errors)


def validate_composition(selection: List[str], registry: Dict[str, Any], patterns_by_id: Dict[str, Dict[str, Any]]) -> Result:
    errors: List[str] = []
    ids = set(selection)
    for pattern_id in selection:
        if pattern_id not in patterns_by_id:
            errors.append(f'unknown selected pattern: {pattern_id}')
    for pattern_id in selection:
        pattern = patterns_by_id.get(pattern_id)
        if not pattern:
            continue
        for required in pattern.get('required_patterns', []):
            if required and required not in ids:
                errors.append(f'missing required pattern: {required}')
        for incompatible in pattern.get('incompatible_patterns', []):
            if incompatible in ids:
                errors.append(f'incompatible patterns: {pattern_id} + {incompatible}')
    return Result(not errors, errors)


def validate_bundle_manifest_object(obj: Dict[str, Any]) -> Result:
    errors = [f'missing bundle field: {key}' for key in ['library_id', 'library_version', 'schema_version', 'release_revision', 'created_at', 'included_patterns', 'file_digests', 'validator_version', 'compatibility'] if key not in obj]
    return Result(not errors, errors)


def _check(check_id: str, passed: bool, *, path: str = '', expected: Any = None, actual: Any = None, message: str = '') -> Check:
    return Check(check_id, 'PASS' if passed else 'FAIL', path, expected, actual, message)


def validate_repository_structure(root: Path) -> List[Check]:
    required_files = [
        'README.md', 'AGENTS.md', 'CONTRIBUTING.md', 'SECURITY.md', 'GOVERNANCE.md', 'library.yaml', 'registry.yaml',
        'schemas/pattern.schema.json', 'schemas/registry.schema.json', 'schemas/source.schema.json', 'schemas/bundle-manifest.schema.json',
        'schemas/selection-request.schema.json', 'schemas/selection-report.schema.json',
        'docs/architecture.md', 'docs/pattern-authoring-guide.md', 'docs/selection-rules.md', 'docs/composition-rules.md',
        'docs/selection-engine.md', 'docs/repository-scope-and-content-policy.md', 'docs/pull-request-checklist.md', 'docs/maturity-model.md', 'docs/versioning.md', 'docs/provenance-policy.md',
        'docs/license-decision.md', 'docs/aos-farm-integration-contract.md', 'provenance/sources.yaml',
        'validators/validate_library.py', *SELECTION_MODULES, *INTEGRATION_TEMPLATE_FILES,
    ]
    missing = [rel for rel in required_files if not (root / rel).exists()]
    return [_check('repository.required_files', not missing, path=str(root), expected='all required files present', actual=missing, message='required repository artifacts')]


def validate_registry(root: Path) -> List[Check]:
    errors: List[str] = []
    try:
        sources_data = load_json(root / 'provenance/sources.yaml')
        source_result = validate_sources(sources_data.get('sources', []))
        errors.extend(source_result.errors)
        registry_data = load_json(root / 'registry.yaml')
    except Exception as exc:
        return [_check('registry.load', False, path='registry.yaml', message=str(exc))]

    pattern_files: List[Tuple[Path, Dict[str, Any], str]] = []
    patterns_by_id: Dict[str, Dict[str, Any]] = {}
    for pattern_file in sorted((root / 'patterns').rglob('*.md')):
        if pattern_file.is_symlink():
            errors.append(f'symlink path not allowed: {pattern_file.relative_to(root)}')
            continue
        try:
            frontmatter, body = parse_frontmatter_and_body(pattern_file.read_text(encoding='utf-8'))
        except Exception as exc:
            errors.append(f'{pattern_file.relative_to(root)}: {exc}')
            continue
        pattern_files.append((pattern_file, frontmatter, body))
        pattern_id = frontmatter.get('pattern_id')
        if pattern_id in patterns_by_id:
            errors.append(f'duplicate pattern_id: {pattern_id}')
        patterns_by_id[pattern_id] = frontmatter
        pattern_result = validate_pattern_object(frontmatter, body, {s['source_id'] for s in sources_data.get('sources', [])}, set(patterns_by_id) | {entry.get('pattern_id') for entry in registry_data.get('patterns', [])}, expected_version=frontmatter.get('version'))
        errors.extend([f'{pattern_file.relative_to(root)}: {error}' for error in pattern_result.errors])

    registry_result = validate_registry_object(registry_data, root, set(patterns_by_id))
    errors.extend(registry_result.errors)
    registry_paths = {entry.get('path') for entry in registry_data.get('patterns', [])}
    actual_paths = {str(path.relative_to(root)) for path, _, _ in pattern_files}
    if registry_paths != actual_paths:
        missing = sorted(actual_paths - registry_paths)
        extra = sorted(registry_paths - actual_paths)
        if missing:
            errors.append(f'file without registry: {missing[0]}')
        if extra:
            errors.append(f'registry without file: {extra[0]}')
    return [_check('registry.integrity', not errors, path='registry.yaml', expected='valid registry and pattern relations', actual=errors, message='registry, provenance, and pattern integrity')]


def _find_dependency_cycle(graph: Dict[str, List[str]]) -> List[str] | None:
    visiting: List[str] = []
    visited: set[str] = set()

    def visit(node: str) -> List[str] | None:
        if node in visiting:
            return visiting[visiting.index(node):] + [node]
        if node in visited:
            return None
        visiting.append(node)
        for child in sorted(graph.get(node, [])):
            cycle = visit(child)
            if cycle:
                return cycle
        visiting.pop()
        visited.add(node)
        return None

    for node in sorted(graph):
        cycle = visit(node)
        if cycle:
            return cycle
    return None


def validate_selection_modules(root: Path) -> List[Check]:
    checks: List[Check] = []
    missing = [rel for rel in SELECTION_MODULES if not (root / rel).is_file()]
    checks.append(_check('selection.modules.present', not missing, path='pattern_selection', expected='all modules present', actual=missing, message='deterministic selection package'))
    try:
        request_schema = load_json(root / 'schemas/selection-request.schema.json')
        report_schema = load_json(root / 'schemas/selection-report.schema.json')
        schema_ok = isinstance(request_schema, dict) and isinstance(report_schema, dict)
        schema_actual: Any = 'parsed' if schema_ok else 'not objects'
    except Exception as exc:
        schema_ok, schema_actual = False, str(exc)
    checks.append(_check('selection.schemas.parse', schema_ok, path='schemas', expected='JSON schemas', actual=schema_actual, message='selection contracts parse'))

    try:
        registry = load_json(root / 'registry.yaml')
        trigger_owner: Dict[str, str] = {}
        graph: Dict[str, List[str]] = {}
        errors: List[str] = []
        capability_re = re.compile(r'^[a-z0-9_]+$')
        ids = {entry.get('pattern_id') for entry in registry.get('patterns', [])}
        for entry in registry.get('patterns', []):
            pattern_id = entry.get('pattern_id', '')
            if entry.get('selection_mode', 'primary') not in {'primary', 'cross_cutting'}:
                errors.append(f'unknown selection_mode: {pattern_id}')
            capabilities = entry.get('capabilities', [])
            if not isinstance(capabilities, list) or not capabilities:
                errors.append(f'missing selection capabilities: {pattern_id}')
            for capability in capabilities:
                if not isinstance(capability, str) or not capability_re.match(capability):
                    errors.append(f'invalid capability id: {pattern_id}:{capability}')
            for trigger in entry.get('triggers', []):
                token = re.sub(r'[^a-z0-9]+', '_', str(trigger).lower()).strip('_')
                owner = trigger_owner.get(token)
                if owner and owner != pattern_id:
                    errors.append(f'duplicate trigger: {trigger}')
                trigger_owner[token] = pattern_id
            frontmatter, _ = parse_frontmatter_and_body((root / entry['path']).read_text(encoding='utf-8'))
            required = [value for value in frontmatter.get('required_patterns', []) if isinstance(value, str) and value.startswith('SOL-')]
            graph[pattern_id] = required
            for relation in required:
                if relation not in ids:
                    errors.append(f'missing required pattern: {relation}')
        cycle = _find_dependency_cycle(graph)
        if cycle:
            errors.append(f'dependency cycle: {" -> ".join(cycle)}')
    except Exception as exc:
        errors = [str(exc)]
    checks.append(_check('selection.registry_contract', not errors, path='registry.yaml', expected='valid selection fields and acyclic dependencies', actual=errors, message='selection index integrity'))

    proc = subprocess.run([sys.executable, '-m', 'pattern_selection.cli', '--help'], cwd=root, capture_output=True, text=True)
    checks.append(_check('selection.cli_import', proc.returncode == 0 and 'select' in proc.stdout, path='pattern_selection.cli', expected=0, actual=proc.returncode, message=(proc.stderr or proc.stdout).strip()))
    return checks


def _fixture_request_path(root: Path, fixture: Dict[str, Any]) -> Path:
    request_path = fixture.get('request_path')
    if not isinstance(request_path, str):
        raise ValueError('missing request_path')
    ok, resolved = ensure_within_root(root, request_path)
    if not ok:
        raise ValueError(resolved)
    path = Path(resolved)
    if not path.is_file():
        raise ValueError(f'missing request file: {request_path}')
    return path


def validate_selection_fixture(root: Path, fixture_path: Path, fixture_type: str) -> Check:
    try:
        fixture = load_json(fixture_path)
        fixture_id = fixture['fixture_id']
        request_path = _fixture_request_path(root, fixture)
        expected_status = fixture['expected_status']
        expected_exit_code = fixture['expected_exit_code']
        if expected_status not in SELECTION_STATUSES:
            raise ValueError(f'unknown expected_status: {expected_status}')
    except Exception as exc:
        return _check(f'selection.{fixture_type}.manifest', False, path=str(fixture_path.relative_to(root)), message=str(exc))

    proc = subprocess.run(
        [sys.executable, '-m', 'pattern_selection.cli', 'select', '--request', str(request_path), '--registry', str(root / 'registry.yaml'), '--json'],
        cwd=root,
        capture_output=True,
        text=True,
    )
    try:
        payload = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        return _check(f'selection.{fixture_type}.{fixture_id}', False, path=str(fixture_path.relative_to(root)), expected='JSON report', actual={'exit_code': proc.returncode, 'stdout': proc.stdout, 'stderr': proc.stderr}, message=f'unstructured CLI output: {exc}')

    actual = {
        'status': payload.get('final_status'),
        'exit_code': proc.returncode,
        'error_code': payload.get('error_code'),
        'message': payload.get('message'),
        'primary_patterns': [item.get('pattern_id') for item in payload.get('primary_patterns', [])],
        'required_patterns': [item.get('pattern_id') for item in payload.get('required_patterns', [])],
    }
    expected = {
        'status': expected_status,
        'exit_code': expected_exit_code,
        'error_code': fixture.get('expected_error_code'),
        'message_contains': fixture.get('expected_message_contains'),
        'primary_patterns': fixture.get('expected_primary_patterns'),
        'required_patterns': fixture.get('expected_required_patterns'),
    }
    passed = actual['status'] == expected_status and actual['exit_code'] == expected_exit_code
    if 'expected_error_code' in fixture:
        passed = passed and actual['error_code'] == fixture['expected_error_code']
    if 'expected_message_contains' in fixture:
        passed = passed and fixture['expected_message_contains'] in (actual['message'] or '')
    if 'expected_primary_patterns' in fixture:
        passed = passed and actual['primary_patterns'] == fixture['expected_primary_patterns']
    if 'expected_required_patterns' in fixture:
        passed = passed and actual['required_patterns'] == fixture['expected_required_patterns']
    return _check(f'selection.{fixture_type}.{fixture_id}', passed, path=str(fixture_path.relative_to(root)), expected=expected, actual=actual, message=(proc.stderr or '').strip())


def validate_positive_fixtures(root: Path) -> List[Check]:
    files = sorted((root / 'fixtures/selection/positive').glob('*.json'))
    if not files:
        return [_check('selection.positive_fixtures.present', False, path='fixtures/selection/positive', message='no positive fixtures')]
    return [validate_selection_fixture(root, path, 'positive') for path in files]


def validate_negative_fixtures(root: Path) -> List[Check]:
    files = sorted((root / 'fixtures/selection/negative').glob('*.json'))
    if not files:
        return [_check('selection.negative_fixtures.present', False, path='fixtures/selection/negative', message='no negative fixtures')]
    return [validate_selection_fixture(root, path, 'negative') for path in files]



def _validate_relative_ref(value: str) -> str | None:
    candidate = Path(value)
    if candidate.is_absolute():
        return 'absolute path is not allowed'
    if '..' in candidate.parts:
        return 'path traversal is not allowed'
    return None


def validate_integration_templates(root: Path) -> List[Check]:
    checks: List[Check] = []
    examples = {
        'integration.snapshot_manifest': 'integration-templates/library-snapshot-manifest.example.yaml',
        'integration.request_provenance': 'integration-templates/selection-request-provenance.example.yaml',
        'integration.selection_consumption': 'integration-templates/selection-consumption-record.example.yaml',
        'integration.decision_ledger': 'integration-templates/selection-decision-ledger.example.yaml',
        'integration.task_breakdown': 'integration-templates/selection-to-task-breakdown.example.yaml',
        'integration.router_handoff': 'integration-templates/selection-router-handoff.example.yaml',
        'integration.update_impact': 'integration-templates/library-update-impact.example.yaml',
    }
    for check_id, rel in examples.items():
        path = root / rel
        try:
            payload = load_json_or_yaml(path)
            errors: List[str] = []
            serialized = json.dumps(payload, ensure_ascii=False)
            if 'APPROVED' in serialized:
                errors.append('approval claim not allowed')
            refs_to_check = []
            if isinstance(payload, dict):
                for key in ['selection_report_ref', 'library_snapshot_ref', 'task_brief_ref', 'human_execution_authorization_ref', 'decision_ref']:
                    value = payload.get(key)
                    if value:
                        refs_to_check.append(value)
                spec = payload.get('specification_ref')
                if isinstance(spec, dict) and spec.get('relative_path'):
                    refs_to_check.append(spec['relative_path'])
                for item in payload.get('pattern_mappings', []) or []:
                    if item.get('blueprint_ref'):
                        refs_to_check.append(item['blueprint_ref'])
            for ref in refs_to_check:
                err = _validate_relative_ref(str(ref))
                if err:
                    errors.append(err)
            if check_id == 'integration.selection_consumption':
                auth = payload.get('authority', {})
                if payload.get('execution_action') != 'NOT_AUTHORIZED':
                    errors.append('execution action must remain NOT_AUTHORIZED')
                if any(auth.get(key) for key in ['approval_granted', 'execution_authorized', 'risk_profile_assigned']):
                    errors.append('authority booleans must remain false')
            if check_id == 'integration.router_handoff':
                rc = payload.get('router_constraints', {})
                elig = payload.get('routing_eligibility', {})
                if elig.get('allowed_to_route'):
                    errors.append('router handoff example must not be eligible by default')
                if any(rc.get(key) for key in ['may_choose_executor', 'may_change_patterns', 'may_change_scope', 'may_resolve_decisions', 'may_grant_authority']):
                    errors.append('router constraints must remain false in example')
            if check_id == 'integration.task_breakdown':
                auth = payload.get('authorization', {})
                if auth.get('task_brief_created') or auth.get('execution_authorized'):
                    errors.append('task breakdown example cannot claim authorization')
            checks.append(_check(check_id, not errors, path=rel, expected='valid non-authoritative integration template', actual=errors or 'valid', message='integration template contract'))
        except Exception as exc:
            checks.append(_check(check_id, False, path=rel, expected='parseable integration template', actual=str(exc), message='integration template contract'))
    return checks


def validate_scope_policy_references(root: Path) -> List[Check]:
    target = 'docs/repository-scope-and-content-policy.md'
    expected_locations = {
        'README.md': 'AOS-SP-REPOSITORY-SCOPE',
        'AGENTS.md': 'AOS-SP-REPOSITORY-SCOPE',
        'CONTRIBUTING.md': 'AOS-SP-REPOSITORY-SCOPE',
        'docs/architecture.md': 'AOS-SP-REPOSITORY-SCOPE',
        'docs/pull-request-checklist.md': 'AOS-SP-REPOSITORY-SCOPE',
        'docs/aos-farm-integration-contract.md': 'AOS-SP-REPOSITORY-SCOPE',
    }
    checks: List[Check] = []
    for rel, marker in expected_locations.items():
        text = (root / rel).read_text(encoding='utf-8')
        passed = target in text and marker in text
        checks.append(_check(f'scope_policy.reference.{rel}', passed, path=rel, expected=f'{target} and {marker}', actual='present' if passed else 'missing', message='repository scope policy reference'))
    return checks

def validate_documentation_contracts(root: Path) -> List[Check]:
    errors: List[str] = []
    for path in root.rglob('*.md'):
        text = path.read_text(encoding='utf-8')
        for marker, label in FORBIDDEN_CLAIMS.items():
            if marker in text:
                errors.append(f'{path.relative_to(root)}: {label}')
    return [_check('documentation.claim_guards', not errors, path='docs', expected='no forbidden approval/evidence claims', actual=errors, message='documentation contract')]


def build_validation_report(checks: Iterable[Check]) -> Result:
    check_list = list(checks)
    failures = [check for check in check_list if check.status != 'PASS']
    errors = [f'{check.check_id}: {check.message or check.actual}' for check in failures]
    return Result(not failures, errors, check_list)


def validate_selection_layer(root: Path, registry_data: Dict[str, Any] | None = None, patterns_by_id: Dict[str, Dict[str, Any]] | None = None) -> Result:
    checks = [*validate_selection_modules(root), *validate_positive_fixtures(root), *validate_negative_fixtures(root)]
    return build_validation_report(checks)


def validate_repo(root: Path = ROOT) -> Result:
    checks = [
        *validate_repository_structure(root),
        *validate_registry(root),
        *validate_selection_modules(root),
        *validate_positive_fixtures(root),
        *validate_negative_fixtures(root),
        *validate_integration_templates(root),
        *validate_scope_policy_references(root),
        *validate_documentation_contracts(root),
    ]
    return build_validation_report(checks)


def output_result(result: Result, json_mode: bool) -> int:
    if json_mode:
        print(json.dumps({'ok': result.ok, 'errors': result.errors, 'checks': [check.to_dict() for check in result.checks]}, ensure_ascii=False, indent=2))
    elif result.ok:
        print('OK')
    else:
        for error in result.errors:
            print(error)
    return 0 if result.ok else 1


def load_fixture(path: Path) -> Dict[str, Any]:
    return load_json(path)


def _legacy_fixture_result(fixture: Dict[str, Any]) -> Result:
    sources_data = load_json(ROOT / 'provenance/sources.yaml')
    source_ids = {source['source_id'] for source in sources_data['sources']}
    registry = load_json(ROOT / 'registry.yaml')
    patterns_by_id: Dict[str, Dict[str, Any]] = {}
    for entry in registry['patterns']:
        frontmatter, _ = parse_frontmatter_and_body((ROOT / entry['path']).read_text(encoding='utf-8'))
        patterns_by_id[frontmatter['pattern_id']] = frontmatter
    kind = fixture['kind']
    if kind == 'pattern':
        return validate_pattern_object(fixture['pattern'], fixture.get('body', ''), source_ids, set(patterns_by_id), expected_version=fixture.get('expected_version', fixture['pattern'].get('version')))
    if kind == 'registry':
        return validate_registry_object(fixture['registry'], ROOT, set(patterns_by_id))
    if kind == 'composition':
        return validate_composition(fixture['selection'], registry, patterns_by_id)
    if kind == 'provenance':
        return validate_sources(fixture['sources'])
    if kind == 'bundle-manifest':
        return validate_bundle_manifest_object(fixture['manifest'])
    if kind == 'pattern-set':
        errors: List[str] = []
        seen = set()
        for pattern in fixture['patterns']:
            if pattern['pattern_id'] in seen:
                errors.append(f'duplicate pattern_id: {pattern["pattern_id"]}')
            seen.add(pattern['pattern_id'])
            errors.extend(validate_pattern_object(pattern, fixture.get('body', ''), source_ids, set(patterns_by_id), expected_version=pattern.get('version')).errors)
        return Result(not errors, errors)
    if kind == 'doctext':
        errors = []
        text = fixture['text']
        for marker, label in FORBIDDEN_CLAIMS.items():
            if marker in text:
                errors.append(label)
        if 'approval' in text.lower():
            errors.append('approval claim')
        return Result(not errors, errors)
    if kind == 'orphan-pattern':
        return Result(False, ['not present in registry'])
    return Result(False, [f'unknown fixture kind: {kind}'])


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--fixture', type=str, default='')
    args = parser.parse_args(argv)
    if args.fixture:
        return output_result(_legacy_fixture_result(load_fixture(Path(args.fixture))), args.json)
    return output_result(validate_repo(ROOT), args.json)


if __name__ == '__main__':
    raise SystemExit(main())
