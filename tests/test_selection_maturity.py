import unittest
from pathlib import Path

from pattern_selection.selection_engine import select_from_paths

ROOT = Path(__file__).resolve().parents[1]
REQUEST = ROOT / 'examples/selection/password-recovery-request.yaml'
REGISTRY = ROOT / 'registry.yaml'


class SelectionMaturityTests(unittest.TestCase):
    def test_report_exposes_selected_pattern_maturities(self):
        outcome = select_from_paths(REQUEST, REGISTRY)
        self.assertEqual(outcome.report.selected_pattern_maturities['SOL-IDENTITY-PASSWORD-RECOVERY'], 'DRAFT')
        self.assertEqual(outcome.report.selected_pattern_maturities['SOL-MESSAGING-TRANSACTIONAL'], 'DRAFT')

    def test_report_exposes_non_authoritative_consumption_guidance(self):
        outcome = select_from_paths(REQUEST, REGISTRY)
        self.assertEqual(outcome.report.selection_consumption['planning_action'], 'DRAFT_TASK_GRAPH_ONLY')
        self.assertEqual(outcome.report.selection_consumption['execution_action'], 'NOT_AUTHORIZED')
        self.assertTrue(outcome.report.selection_consumption['human_review_required'])
        self.assertFalse(outcome.report.authority.approval_granted)
        self.assertFalse(outcome.report.authority.execution_authorized)
        self.assertFalse(outcome.report.authority.risk_profile_assigned)


if __name__ == '__main__':
    unittest.main()
