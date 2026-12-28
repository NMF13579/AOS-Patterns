import unittest
from pathlib import Path
from pattern_selection.registry_loader import load_registry,load_selection_request
from pattern_selection.selection_engine import select
ROOT=Path(__file__).resolve().parents[1]
PID='SOL-DEVOPS-POST-RELEASE-HYGIENE'
class PostReleaseHygiene(unittest.TestCase):
    def test_selection(self):
        registry=load_registry(ROOT/'registry.yaml')
        self.assertEqual(registry.patterns[PID].maturity,'DRAFT')
        for cap in ('repository_hygiene','post_release_cleanup','typo_fix'):
            req={'request_id':'HYG-'+cap,'schema_version':1,'capabilities':[cap],
                 'requirements':[{'requirement_id':'REQ','acceptance_criteria':[{'criterion_id':'C','capabilities':[cap]}]}]}
            result=select(load_selection_request(req),registry).to_dict()
            self.assertEqual(result,select(load_selection_request(req),registry).to_dict())
            self.assertFalse(any(result['authority'].values()))
            if cap=='typo_fix':
                self.assertEqual(result['final_status'],'NO_MATCH')
                self.assertEqual(result['primary_patterns'],[])
            else:
                self.assertEqual([x['pattern_id'] for x in result['primary_patterns']],[PID])
                self.assertEqual(result['final_status'],'MISSING_PREREQUISITE')
                self.assertTrue(result['validation_obligations'])
                self.assertEqual(result['selection_consumption']['execution_action'],'NOT_AUTHORIZED')
