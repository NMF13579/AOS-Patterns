import unittest
from pathlib import Path

from pattern_selection.coverage_mapper import build_coverage_matrix
from pattern_selection.registry_loader import load_registry
from pattern_selection.selection_engine import select_from_paths

ROOT = Path(__file__).resolve().parents[1]
REQUEST = ROOT / 'examples/selection/password-recovery-request.yaml'
REGISTRY = ROOT / 'registry.yaml'


class CoverageMapperTests(unittest.TestCase):
    def test_password_recovery_coverage_is_planned(self):
        report = select_from_paths(REQUEST, REGISTRY)
        coverage = build_coverage_matrix(report)
        item = next(c for c in coverage if c.criterion_id == 'REQ-AUTH-001.1')
        self.assertEqual(item.planning_status, 'PLANNED')
        self.assertIn('SOL-IDENTITY-PASSWORD-RECOVERY', item.matched_patterns)

