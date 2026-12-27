import unittest
from pathlib import Path

from ux_knowledge.request_loader import load_ux_review_request, UXRequestLoaderError

ROOT = Path(__file__).resolve().parents[1]

class UXRequestTests(unittest.TestCase):
    def test_load_valid_request(self):
        request = load_ux_review_request(ROOT / 'examples/ux-review/password-recovery-incomplete.yaml')
        self.assertEqual(request.request_id, 'UX-PR-INCOMPLETE')
        self.assertIn('SOL-IDENTITY-PASSWORD-RECOVERY', request.selected_solution_patterns)
        self.assertEqual(request.pages[0].page_id, 'PAGE-SIGN-IN')

    def test_authority_fields_are_rejected(self):
        with self.assertRaises(UXRequestLoaderError):
            load_ux_review_request(ROOT / 'fixtures/ux-review/negative/requests/request-with-authority.yaml')
