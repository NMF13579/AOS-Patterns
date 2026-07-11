import json
import unittest
from pathlib import Path

from pattern_selection.registry_loader import load_registry
from pattern_selection.selection_engine import select_from_paths, load_selection_request

ROOT = Path(__file__).resolve().parents[1]
REQUEST = ROOT / 'examples/selection/password-recovery-request.yaml'
REGISTRY = ROOT / 'registry.yaml'


class SelectionEngineTests(unittest.TestCase):
    def test_load_selection_request(self):
        req = load_selection_request(REQUEST)
        self.assertEqual(req.request_id, 'EXAMPLE-PASSWORD-RECOVERY')
        self.assertIn('password_recovery', req.capabilities)

    def test_password_recovery_selection_is_deterministic(self):
        registry = load_registry(REGISTRY)
        first = select_from_paths(REQUEST, REGISTRY)
        second = select_from_paths(REQUEST, REGISTRY)
        self.assertEqual(first.status, 'SELECTION_COMPLETE_WITH_DECISIONS')
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual([p.pattern_id for p in first.primary_patterns], ['SOL-IDENTITY-PASSWORD-RECOVERY'])
        self.assertIn('SOL-MESSAGING-TRANSACTIONAL', [p.pattern_id for p in first.required_patterns])
        self.assertEqual(first.request.request_id, 'EXAMPLE-PASSWORD-RECOVERY')
        self.assertEqual(registry.library_id, 'AOS-SOLUTION-PATTERNS')

