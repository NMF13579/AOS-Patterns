"""Regression checks for the bounded UI/UX pilot contract; no product execution."""
import json
from pathlib import Path
import unittest

from pattern_selection.registry_loader import load_registry, load_selection_request
from pattern_selection.selection_engine import select

ROOT = Path(__file__).resolve().parents[1]
CARDS = {
    'SOL-UX-VISUAL-REGRESSION': 'visual_regression',
    'SOL-UX-ACCESSIBILITY-RESPONSIVE': 'accessibility_responsive',
    'SOL-UX-AGENT-USABILITY': 'agent_usability_audit',
    'SOL-UX-HUMAN-ACCEPTANCE': 'risk_based_human_acceptance',
}
SOURCE = 'REF_UIUX_PILOT_20261228'


class UIUXPilotContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry(ROOT / 'registry.yaml')

    def request(self, pid, ready=True):
        p = self.registry.patterns[pid]
        cap = CARDS[pid]
        return load_selection_request({
            'request_id': 'UIUX-SYNTHETIC',
            'schema_version': 1,
            'capabilities': [cap],
            'requirements': [{
                'requirement_id': 'REQ-UIUX',
                'acceptance_criteria': [{'criterion_id': 'AC-UIUX', 'capabilities': [cap]}],
            }],
            'explicit_decisions': ({x.split(':', 1)[1]: True for x in p.prerequisites}
                                   if ready else {}),
        })

    def test_pilot_provenance_and_card_identity(self):
        registry = json.loads((ROOT / 'registry.yaml').read_text())
        sources = json.loads((ROOT / 'provenance/sources.yaml').read_text())
        source = next(s for s in sources['sources'] if s['source_id'] == SOURCE)
        self.assertIn('project_observation', source['authority_level'])
        self.assertTrue((ROOT / source['url']).is_file())
        for entry in registry['patterns']:
            if entry['pattern_id'] in CARDS:
                with self.subTest(pid=entry['pattern_id']):
                    p = self.registry.patterns[entry['pattern_id']]
                    self.assertEqual(p.version, '0.2.0')
                    self.assertEqual(p.maturity, 'DRAFT')
                    self.assertEqual(p.status, 'DRAFT')
                    self.assertEqual(entry['source_ids'], list(p.source_ids))
                    self.assertIn(SOURCE, p.source_ids)
                    self.assertEqual(entry['related_patterns'], list(p.related_patterns))
                    self.assertFalse(p.required_patterns)

    def test_selection_keeps_checks_scoped_and_advisory(self):
        for pid in CARDS:
            with self.subTest(pid=pid):
                req = self.request(pid)
                report = select(req, self.registry).to_dict()
                self.assertEqual(report, select(req, self.registry).to_dict())
                self.assertEqual([x['pattern_id'] for x in report['primary_patterns']], [pid])
                self.assertFalse(report['required_patterns'])
                self.assertFalse(any(report['authority'].values()))
                self.assertEqual(report['selection_consumption']['execution_action'], 'NOT_AUTHORIZED')
                obligations = report['validation_obligations']
                self.assertTrue(obligations)
                self.assertTrue(all(x['required_by_patterns'] == [pid] for x in obligations))
                self.assertTrue(all(x['matched_criteria'] == ['AC-UIUX'] for x in obligations))
                self.assertEqual(select(self.request(pid, ready=False), self.registry).to_dict()
                                 ['final_status'], 'MISSING_PREREQUISITE')

    def test_machine_obligations_expose_pilot_controls(self):
        # Assert meaningful new obligations reach the consumer, not merely the prose.
        expected = {
            'SOL-UX-VISUAL-REGRESSION': ['геометрии/обычной интеракции', 'forced click'],
            'SOL-UX-ACCESSIBILITY-RESPONSIVE': ['сохранённом Tab reachability', 'видимая подпись и реальный результат'],
            'SOL-UX-AGENT-USABILITY': ['visible label/AX name/actual outcome', 'объективным фокус-контролем'],
            'SOL-UX-HUMAN-ACCEPTANCE': ['human/device evidence', 'out-of-scope'],
        }
        for pid, markers in expected.items():
            with self.subTest(pid=pid):
                report = select(self.request(pid), self.registry).to_dict()
                required = '\n'.join(x['description'] for x in report['validation_obligations']
                                     if x['blocking'])
                for marker in markers:
                    self.assertIn(marker, required)
        report = select(self.request('SOL-UX-AGENT-USABILITY'), self.registry).to_dict()
        conditional = '\n'.join(x['description'] for x in report['validation_obligations']
                                if not x['blocking'])
        self.assertIn('скрытый заранее фиксированный эталон', conditional)
        self.assertIn('TP/FP/FN', conditional)
        self.assertIn('время/токены', conditional)
        self.assertIn('чистые контроли', conditional)


if __name__ == '__main__':
    unittest.main()
