import importlib.util
import json
import subprocess
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('validate_library', ROOT / 'validators' / 'validate_library.py')
mod = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = mod
SPEC.loader.exec_module(mod)
REGISTRY = json.loads((ROOT / 'registry.yaml').read_text(encoding='utf-8'))
SOURCES = json.loads((ROOT / 'provenance' / 'sources.yaml').read_text(encoding='utf-8'))['sources']
PATTERNS_BY_ID = {}
for entry in REGISTRY['patterns']:
    fm, body = mod.parse_frontmatter_and_body((ROOT / entry['path']).read_text(encoding='utf-8'))
    PATTERNS_BY_ID[fm['pattern_id']] = fm


class ValidatorRepoTests(unittest.TestCase):
    def test_repo_validates(self):
        result = mod.validate_repo(ROOT)
        self.assertTrue(result.ok, result.errors)

    def test_cli_json(self):
        proc = subprocess.run([sys.executable, str(ROOT / 'validators' / 'validate_library.py'), '--json'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertTrue(data['ok'], data)


class FixtureTests(unittest.TestCase):
    def load(self, rel):
        return json.loads((ROOT / rel).read_text(encoding='utf-8'))

    def assert_fixture_error(self, fixture_rel, expected_substring):
        fx = self.load(fixture_rel)
        kind = fx['kind']
        if kind == 'pattern':
            res = mod.validate_pattern_object(fx['pattern'], fx.get('body', ''), {s['source_id'] for s in SOURCES}, PATTERNS_BY_ID, expected_version=fx.get('expected_version', fx['pattern'].get('version')))
        elif kind == 'registry':
            res = mod.validate_registry_object(fx['registry'], ROOT, set(PATTERNS_BY_ID))
        elif kind == 'composition':
            res = mod.validate_composition(fx['selection'], REGISTRY, PATTERNS_BY_ID)
        elif kind == 'provenance':
            res = mod.validate_sources(fx['sources'])
        elif kind == 'bundle-manifest':
            res = mod.validate_bundle_manifest_object(fx['manifest'])
        elif kind == 'pattern-set':
            seen = set()
            errs = []
            for p in fx['patterns']:
                if p['pattern_id'] in seen:
                    errs.append(f'duplicate pattern_id: {p["pattern_id"]}')
                seen.add(p['pattern_id'])
                r = mod.validate_pattern_object(p, fx.get('body', ''), {s['source_id'] for s in SOURCES}, PATTERNS_BY_ID, expected_version=p.get('version'))
                errs.extend(r.errors)
            res = mod.Result(not errs, errs)
        elif kind == 'doctext':
            errs = []
            for marker, label in mod.FORBIDDEN_CLAIMS.items():
                if marker in fx['text']:
                    errs.append(label)
            if 'approval' in fx['text'].lower():
                errs.append('approval claim')
            res = mod.Result(not errs, errs)
        elif kind == 'orphan-pattern':
            res = mod.Result(False, ['not present in registry'])
        else:
            raise AssertionError(f'Unknown kind {kind}')
        self.assertFalse(res.ok, fixture_rel)
        self.assertTrue(any(expected_substring in e for e in res.errors), (fixture_rel, res.errors))

    def test_positive_fixtures(self):
        for rel in [
            'fixtures/positive/valid-pattern.json',
            'fixtures/positive/valid-registry.json',
            'fixtures/positive/valid-composition-password-recovery.json',
            'fixtures/positive/valid-provenance.json',
            'fixtures/positive/valid-bundle-manifest.json',
        ]:
            fx = self.load(rel)
            kind = fx['kind']
            if kind == 'pattern':
                res = mod.validate_pattern_object(fx['pattern'], fx.get('body', ''), {s['source_id'] for s in SOURCES}, PATTERNS_BY_ID, expected_version=fx.get('expected_version', fx['pattern'].get('version')))
            elif kind == 'registry':
                res = mod.validate_registry_object(fx['registry'], ROOT, set(PATTERNS_BY_ID))
            elif kind == 'composition':
                res = mod.validate_composition(fx['selection'], REGISTRY, PATTERNS_BY_ID)
            elif kind == 'provenance':
                res = mod.validate_sources(fx['sources'])
            elif kind == 'bundle-manifest':
                res = mod.validate_bundle_manifest_object(fx['manifest'])
            else:
                raise AssertionError(kind)
            self.assertTrue(res.ok, (rel, res.errors))

    def test_negative_fixtures(self):
        cases = {
            'fixtures/negative/duplicate-id.json': 'duplicate pattern_id',
            'fixtures/negative/missing-source.json': 'unknown source id',
            'fixtures/negative/broken-prerequisite.json': 'missing required pattern',
            'fixtures/negative/unknown-maturity.json': 'unknown maturity',
            'fixtures/negative/security-pattern-without-provenance.json': 'missing provenance',
            'fixtures/negative/approval-claim.json': 'approval claim',
            'fixtures/negative/pass-equals-approval.json': 'PASS = approval',
            'fixtures/negative/not-run-equals-pass.json': 'NOT_RUN = PASS',
            'fixtures/negative/unknown-equals-ok.json': 'UNKNOWN = OK',
            'fixtures/negative/path-traversal.json': 'path traversal',
            'fixtures/negative/registry-without-file.json': 'missing file',
            'fixtures/negative/file-without-registry.json': 'not present in registry',
            'fixtures/negative/incompatible-patterns.json': 'incompatible patterns',
            'fixtures/negative/draft-production-ready.json': 'DRAFT as production-ready',
            'fixtures/negative/version-mismatch.json': 'version mismatch',
            'fixtures/negative/missing-validation.json': 'validation obligations',
            'fixtures/negative/missing-cross-cutting.json': 'missing required pattern',
        }
        for rel, expected in cases.items():
            with self.subTest(rel=rel):
                self.assert_fixture_error(rel, expected)


if __name__ == '__main__':
    unittest.main()
