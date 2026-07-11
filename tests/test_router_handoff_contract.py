import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('validate_library', ROOT / 'validators' / 'validate_library.py')
mod = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = mod
SPEC.loader.exec_module(mod)


class RouterHandoffContractTests(unittest.TestCase):
    def test_router_handoff_example_is_present_and_non_authoritative(self):
        path = ROOT / 'integration-templates/selection-router-handoff.example.yaml'
        self.assertTrue(path.exists(), str(path))
        payload = mod.load_json_or_yaml(path)
        self.assertFalse(payload['routing_eligibility']['allowed_to_route'])
        self.assertFalse(payload['router_constraints']['may_choose_executor'])
        self.assertFalse(payload['router_constraints']['may_change_patterns'])
        self.assertFalse(payload['router_constraints']['may_grant_authority'])

    def test_validator_reports_router_handoff_pass(self):
        checks = mod.validate_integration_templates(ROOT)
        target = [c for c in checks if c.check_id == 'integration.router_handoff']
        self.assertEqual(len(target), 1, [c.to_dict() for c in checks])
        self.assertEqual(target[0].status, 'PASS', target[0].to_dict())


if __name__ == '__main__':
    unittest.main()
