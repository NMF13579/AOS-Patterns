import json
import unittest
from pathlib import Path

from pattern_selection.registry_loader import RegistryLoaderError, load_selection_request
from pattern_selection.selection_engine import select_from_paths

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / 'registry.yaml'
REQUEST = ROOT / 'examples/selection/password-recovery-request.yaml'


class RequestProvenanceTests(unittest.TestCase):
    def test_request_can_load_optional_provenance(self):
        req = load_selection_request({
            'request_id': 'REQ-PROV-1',
            'schema_version': 1,
            'capabilities': ['password_recovery'],
            'requirements': [
                {
                    'requirement_id': 'REQ-AUTH-001',
                    'acceptance_criteria': [
                        {'criterion_id': 'REQ-AUTH-001.1', 'capabilities': ['password_recovery']}
                    ],
                }
            ],
            'provenance': {
                'specification_ref': {
                    'relative_path': 'specs/password-recovery.md',
                    'revision': 'abc123',
                    'digest': 'sha256:' + ('a' * 64),
                },
                'requirement_mappings': [
                    {
                        'requirement_id': 'REQ-AUTH-001',
                        'source_locator': '#password-recovery',
                        'extracted_capabilities': ['password_recovery'],
                    }
                ],
                'extraction_mode': 'manual_or_ai_assisted',
                'human_verified': False,
                'scope_expansion_detected': False,
            },
        })
        self.assertEqual(req.provenance.specification_ref.relative_path, 'specs/password-recovery.md')
        self.assertEqual(req.provenance.requirement_mappings[0].requirement_id, 'REQ-AUTH-001')

    def test_absolute_provenance_path_is_rejected(self):
        with self.assertRaises(RegistryLoaderError):
            load_selection_request({
                'request_id': 'REQ-PROV-ABS',
                'schema_version': 1,
                'capabilities': ['password_recovery'],
                'requirements': [
                    {
                        'requirement_id': 'REQ-AUTH-001',
                        'acceptance_criteria': [
                            {'criterion_id': 'REQ-AUTH-001.1', 'capabilities': ['password_recovery']}
                        ],
                    }
                ],
                'provenance': {
                    'specification_ref': {
                        'relative_path': '/tmp/spec.md',
                        'revision': 'abc123',
                        'digest': 'sha256:' + ('a' * 64),
                    },
                    'requirement_mappings': [],
                    'extraction_mode': 'manual_or_ai_assisted',
                    'human_verified': False,
                    'scope_expansion_detected': False,
                },
            })

    def test_unknown_requirement_mapping_is_rejected(self):
        with self.assertRaises(RegistryLoaderError):
            load_selection_request({
                'request_id': 'REQ-PROV-UNK',
                'schema_version': 1,
                'capabilities': ['password_recovery'],
                'requirements': [
                    {
                        'requirement_id': 'REQ-AUTH-001',
                        'acceptance_criteria': [
                            {'criterion_id': 'REQ-AUTH-001.1', 'capabilities': ['password_recovery']}
                        ],
                    }
                ],
                'provenance': {
                    'specification_ref': {
                        'relative_path': 'specs/password-recovery.md',
                        'revision': 'abc123',
                        'digest': 'sha256:' + ('a' * 64),
                    },
                    'requirement_mappings': [
                        {
                            'requirement_id': 'REQ-UNKNOWN',
                            'source_locator': '#password-recovery',
                            'extracted_capabilities': ['password_recovery'],
                        }
                    ],
                    'extraction_mode': 'manual_or_ai_assisted',
                    'human_verified': False,
                    'scope_expansion_detected': False,
                },
            })

    def test_missing_provenance_is_reported_not_provided(self):
        outcome = select_from_paths(REQUEST, REGISTRY)
        self.assertEqual(outcome.report.provenance_status, 'NOT_PROVIDED')
        self.assertTrue(any(d.decision_id == 'selection_request_provenance_not_provided' for d in outcome.unresolved_decisions))


if __name__ == '__main__':
    unittest.main()
