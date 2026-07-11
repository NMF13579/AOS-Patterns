import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('validate_library', ROOT / 'validators' / 'validate_library.py')
mod = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = mod
SPEC.loader.exec_module(mod)


class IntegrationTemplateTests(unittest.TestCase):
    def test_required_integration_template_files_exist(self):
        required = [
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
        missing = [rel for rel in required if not (ROOT / rel).exists()]
        self.assertEqual(missing, [], missing)

    def test_validator_reports_integration_templates_pass(self):
        checks = mod.validate_integration_templates(ROOT)
        failed = [c.to_dict() for c in checks if c.status != 'PASS']
        self.assertEqual(failed, [], failed)

    def test_selection_consumption_example_does_not_grant_authority(self):
        payload = mod.load_json_or_yaml(ROOT / 'integration-templates/selection-consumption-record.example.yaml')
        self.assertEqual(payload['execution_action'], 'NOT_AUTHORIZED')
        self.assertTrue(payload['human_review_required'])
        self.assertFalse(payload['authority']['approval_granted'])
        self.assertFalse(payload['authority']['execution_authorized'])
        self.assertFalse(payload['authority']['risk_profile_assigned'])


if __name__ == '__main__':
    unittest.main()
