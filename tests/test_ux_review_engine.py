import unittest
from pathlib import Path

from ux_knowledge.review_engine import review_from_paths

ROOT = Path(__file__).resolve().parents[1]
UX_REGISTRY = ROOT / 'ux-patterns/registry.yaml'
SOLUTION_REGISTRY = ROOT / 'registry.yaml'

class UXReviewEngineTests(unittest.TestCase):
    def test_password_recovery_incomplete_generates_required_suggestions(self):
        outcome = review_from_paths(ROOT / 'examples/ux-review/password-recovery-incomplete.yaml', UX_REGISTRY, SOLUTION_REGISTRY)
        self.assertEqual(outcome.review_status, 'REVIEW_COMPLETE_WITH_SUGGESTIONS')
        types_and_items = {(s.suggestion_type, s.proposed_item) for s in outcome.report.suggestions}
        self.assertIn(('missing_page', 'PAGE-PASSWORD-RESET'), types_and_items)
        self.assertIn(('missing_state', 'expired_token'), types_and_items)
        self.assertIn(('missing_state', 'consumed_token'), types_and_items)
        self.assertIn(('missing_element', 'NAV-BACK-SIGN-IN'), types_and_items)

    def test_password_recovery_complete_has_no_required_gaps(self):
        outcome = review_from_paths(ROOT / 'examples/ux-review/password-recovery-complete.yaml', UX_REGISTRY, SOLUTION_REGISTRY)
        self.assertEqual(outcome.review_status, 'REVIEW_COMPLETE')
        required = [s for s in outcome.report.suggestions if s.importance in {'REQUIRED_BY_REQUEST', 'REQUIRED_FOR_SELECTED_PATTERN'}]
        self.assertEqual(required, [])

    def test_bulk_messaging_incomplete_detects_review_and_results_pages(self):
        outcome = review_from_paths(ROOT / 'examples/ux-review/bulk-messaging-incomplete.yaml', UX_REGISTRY, SOLUTION_REGISTRY)
        items = {(s.suggestion_type, s.proposed_item) for s in outcome.report.suggestions}
        self.assertIn(('missing_page', 'PAGE-CAMPAIGN-LIST'), items)
        self.assertIn(('missing_page', 'PAGE-CAMPAIGN-REVIEW'), items)
        self.assertIn(('missing_page', 'PAGE-CAMPAIGN-RESULTS'), items)

    def test_role_management_incomplete_detects_access_conflict(self):
        outcome = review_from_paths(ROOT / 'examples/ux-review/role-management-incomplete.yaml', UX_REGISTRY, SOLUTION_REGISTRY)
        items = {(s.suggestion_type, s.proposed_item) for s in outcome.report.suggestions}
        self.assertIn(('possible_access_conflict', 'PAGE-ROLE-EDITOR'), items)

    def test_same_page_state_is_not_reported_as_both_state_and_failure_path(self):
        outcome = review_from_paths(ROOT / 'examples/ux-review/password-recovery-incomplete.yaml', UX_REGISTRY, SOLUTION_REGISTRY)
        typed = {(s.suggestion_type, s.proposed_item, s.target.get('page_id')) for s in outcome.report.suggestions}
        self.assertIn(('missing_state', 'expired_token', 'PAGE-PASSWORD-RESET'), typed)
        self.assertNotIn(('missing_failure_path', 'expired_token', 'PAGE-PASSWORD-RESET'), typed)
        self.assertNotIn(('missing_failure_path', 'consumed_token', 'PAGE-PASSWORD-RESET'), typed)
        self.assertNotIn(('missing_failure_path', 'network_error', 'PAGE-PASSWORD-RECOVERY'), typed)
