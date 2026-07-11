import unittest
from pathlib import Path

from pattern_selection.compatibility_checker import check_compatibility
from pattern_selection.registry_loader import load_registry
from pattern_selection.selection_engine import load_selection_request

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / 'registry.yaml'
REQUEST = ROOT / 'examples/selection/bulk-messaging.json'


class CompatibilityCheckerTests(unittest.TestCase):
    def test_bulk_and_transactional_conflict(self):
        registry = load_registry(REGISTRY)
        conflicts = check_compatibility(['SOL-MESSAGING-TRANSACTIONAL', 'SOL-MESSAGING-BULK'], registry)
        self.assertTrue(conflicts)
        self.assertTrue(any('SOL-MESSAGING-TRANSACTIONAL' in c.patterns and 'SOL-MESSAGING-BULK' in c.patterns for c in conflicts))

