import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('validate_library', ROOT / 'validators' / 'validate_library.py')
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)

class UXValidatorTests(unittest.TestCase):
    def test_ux_validator_checks_pass(self):
        checks = [
            *MOD.validate_ux_repository_structure(ROOT),
            *MOD.validate_ux_registry(ROOT),
            *MOD.validate_ux_schemas(ROOT),
            *MOD.validate_ux_patterns(ROOT),
            *MOD.validate_solution_to_ux_links(ROOT),
            *MOD.validate_ux_positive_fixtures(ROOT),
            *MOD.validate_ux_negative_fixtures(ROOT),
            *MOD.validate_ux_authority_boundary(ROOT),
            *MOD.validate_ux_documentation(ROOT),
        ]
        failed = [c for c in checks if c.status != 'PASS']
        self.assertEqual(failed, [], failed)


    def test_positive_fixture_exact_required_contract_rejects_missing_or_extra_required_items(self):
        fixture = json.loads((ROOT / 'fixtures/ux-review/positive/password-recovery-incomplete.json').read_text(encoding='utf-8'))
        fixture['expected_required_suggestions_exact'] = fixture['expected_required_suggestions_exact'][:-1]
        tmp_dir = ROOT / '.aos-tmp'
        tmp_dir.mkdir(exist_ok=True)
        path = tmp_dir / 'ux-fixture-exactness-test.json'
        path.write_text(json.dumps(fixture), encoding='utf-8')
        self.addCleanup(lambda: path.unlink(missing_ok=True))
        check = MOD.validate_ux_fixture(ROOT, path, 'positive')
        self.assertEqual(check.status, 'FAIL', check.to_dict())
