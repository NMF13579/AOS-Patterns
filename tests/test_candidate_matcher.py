import unittest
from pathlib import Path

from pattern_selection.candidate_matcher import match_candidates
from pattern_selection.registry_loader import load_registry
from pattern_selection.selection_engine import load_selection_request

ROOT = Path(__file__).resolve().parents[1]
REQUEST = ROOT / 'examples/selection/password-recovery-request.yaml'
REGISTRY = ROOT / 'registry.yaml'


class CandidateMatcherTests(unittest.TestCase):
    def test_password_recovery_candidate_matches_capabilities(self):
        request = load_selection_request(REQUEST)
        registry = load_registry(REGISTRY)
        matches = match_candidates(request, registry)
        by_id = {m.pattern_id: m for m in matches}
        self.assertIn('SOL-IDENTITY-PASSWORD-RECOVERY', by_id)
        rec = by_id['SOL-IDENTITY-PASSWORD-RECOVERY']
        self.assertIn('password_recovery', rec.matched_capabilities)
        self.assertGreater(rec.score, 0)
        self.assertEqual(rec.candidate_status, 'eligible')

