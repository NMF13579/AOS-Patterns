from __future__ import annotations

from dataclasses import replace
from pathlib import Path
from repo_runtime import confined_path
from typing import Any, Dict, Mapping

from .formats import load_data
from .models import Registry, RegistryPattern, SelectionRequest, normalize_token, dedupe_preserve_order

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_REQUEST_KEYS = {'request_id', 'schema_version', 'capabilities', 'requirements'}
REQUEST_SCHEMA_VERSION = 1
REGISTRY_SCHEMA_VERSION = 1


class RegistryLoaderError(ValueError):
    pass


def _ensure_within_root(root: Path, path: Path) -> Path:
    try:
        return confined_path(root, path)
    except (ValueError, OSError, RuntimeError) as exc:
        raise RegistryLoaderError(f'unsafe library path: {path}') from exc


def _load_pattern_from_path(root: Path, rel_path: str) -> tuple[dict, str]:
    if Path(rel_path).is_absolute():
        raise RegistryLoaderError(f'absolute path not allowed: {rel_path}')
    if '..' in Path(rel_path).parts:
        raise RegistryLoaderError(f'path traversal not allowed: {rel_path}')
    target = _ensure_within_root(root, root / rel_path)
    if target.is_symlink():
        raise RegistryLoaderError(f'symlink path not allowed: {rel_path}')
    data = target.read_text(encoding='utf-8')
    if not data.startswith('---'):
        raise RegistryLoaderError(f'missing frontmatter: {rel_path}')
    end = data.find('\n---\n', 4)
    if end < 0:
        raise RegistryLoaderError(f'unterminated frontmatter: {rel_path}')
    from json import loads
    fm = loads(data[4:end])
    body = data[end + 5:]
    return fm, body


def load_selection_request(source: str | Path | Mapping[str, Any]) -> SelectionRequest:
    if isinstance(source, Mapping):
        data = dict(source)
    else:
        path = Path(source)
        data = load_data(path)
    if not isinstance(data, dict):
        raise RegistryLoaderError('selection request must be an object')
    extra = set(data) - {
        'request_id', 'schema_version', 'capabilities', 'constraints', 'requirements', 'explicit_decisions', 'unknowns',
        'excluded_patterns', 'preferred_patterns', 'provenance'
    }
    if extra:
        raise RegistryLoaderError(f'unknown request fields: {sorted(extra)[0]}')
    missing = REQUIRED_REQUEST_KEYS - set(data)
    if missing:
        raise RegistryLoaderError(f'missing request fields: {sorted(missing)[0]}')
    if int(data['schema_version']) != REQUEST_SCHEMA_VERSION:
        raise RegistryLoaderError('unsupported request schema version')
    for cap in data.get('capabilities', []):
        if not isinstance(cap, str) or not normalize_token(cap):
            raise RegistryLoaderError('invalid capability identifier')
    provenance = data.get('provenance')
    if provenance is not None:
        if not isinstance(provenance, dict):
            raise RegistryLoaderError('provenance must be an object')
        spec = provenance.get('specification_ref')
        if not isinstance(spec, dict):
            raise RegistryLoaderError('missing provenance specification_ref')
        rel = str(spec.get('relative_path', ''))
        p = Path(rel)
        if p.is_absolute():
            raise RegistryLoaderError('absolute provenance path not allowed')
        if '..' in p.parts:
            raise RegistryLoaderError('path traversal not allowed in provenance path')
        req_ids = {str(item.get('requirement_id')) for item in data.get('requirements', [])}
        for mapping in provenance.get('requirement_mappings', []):
            if str(mapping.get('requirement_id')) not in req_ids:
                raise RegistryLoaderError('unknown requirement mapping')
            for mapped_cap in mapping.get('extracted_capabilities', []):
                if not isinstance(mapped_cap, str) or not normalize_token(mapped_cap):
                    raise RegistryLoaderError('invalid capability identifier')
    return SelectionRequest.from_dict(data)


def load_registry(source: str | Path | Mapping[str, Any]) -> Registry:
    if isinstance(source, Mapping):
        data = dict(source)
        root = ROOT
    else:
        path = Path(source).absolute()
        root = path.parent
        path = _ensure_within_root(root, path)
        data = load_data(path)
    if not isinstance(data, dict):
        raise RegistryLoaderError('registry must be an object')
    missing = {'registry_id', 'schema_version', 'registry_version', 'patterns'} - set(data)
    if missing:
        raise RegistryLoaderError(f'missing registry fields: {sorted(missing)[0]}')
    if int(data['schema_version']) != REGISTRY_SCHEMA_VERSION:
        raise RegistryLoaderError('unsupported registry schema version')
    if not isinstance(source, Mapping):
        try:
            library = load_data(_ensure_within_root(root, root / 'library.yaml'))
        except (ValueError, OSError) as exc:
            raise RegistryLoaderError('missing or malformed library identity') from exc
        if (not isinstance(library, dict) or data['registry_id'] != 'AOS-SOLUTION-PATTERNS-REGISTRY'
                or library.get('library_id') != 'AOS-SOLUTION-PATTERNS'
                or library.get('schema_version') != data['schema_version']
                or library.get('library_version') != data['registry_version']):
            raise RegistryLoaderError('library and registry identity mismatch')
    patterns: dict[str, RegistryPattern] = {}
    for entry in data.get('patterns', []):
        rel_path = entry['path']
        fm, body = _load_pattern_from_path(root, rel_path)
        if any(not entry.get(key) or entry.get(key) != fm.get(key) for key in ('pattern_id', 'version', 'maturity', 'category', 'title')):
            raise RegistryLoaderError(f'registry/card identity mismatch: {rel_path}')
        spec = RegistryPattern.from_dicts(entry, fm, body)
        if spec.pattern_id in patterns:
            raise RegistryLoaderError(f'duplicate pattern_id: {spec.pattern_id}')
        patterns[spec.pattern_id] = spec
    return Registry(
        library_id=str(data['registry_id']).replace('AOS-SOLUTION-PATTERNS-REGISTRY', 'AOS-SOLUTION-PATTERNS'),
        library_version=str(data.get('registry_version', '0.1.0')),
        registry_version=str(data.get('registry_version', '0.1.0')),
        patterns=patterns,
        root=root,
    )
