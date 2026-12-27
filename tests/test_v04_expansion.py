"""Fixed acceptance cases for the v0.4 additive catalog; no product execution."""
import json
from pathlib import Path
import unittest
from pattern_selection.registry_loader import load_registry,load_selection_request
from pattern_selection.selection_engine import select

ROOT=Path(__file__).resolve().parents[1]
EXPECTED={
 'SOL-ARCH-MODULAR-MONOLITH':'modular_monolith', 'SOL-ARCH-LAYER-BOUNDARIES':'layer_boundaries',
 'SOL-ARCH-SERVICE-REPOSITORY':'service_repository', 'SOL-ARCH-ADAPTER':'external_adapter',
 'SOL-API-CONTRACT-VERSIONING':'api_contract_versioning','SOL-API-ERRORS-PAGINATION':'api_errors_pagination',
 'SOL-DATA-TRANSACTION-INTEGRITY':'transaction_integrity','SOL-DATA-SECURE-FILES':'secure_file_handling',
 'SOL-DATA-OFFLINE-SYNC':'offline_sync','SOL-TEST-STRATEGY':'test_strategy',
 'SOL-TEST-CONTRACT':'contract_testing','SOL-TEST-REGRESSION-ORACLE':'regression_oracle',
 'SOL-CI-REPRODUCIBLE':'reproducible_ci','SOL-CI-RELEASE-ROLLBACK':'release_rollback',
 'SOL-RELIABILITY-TIMEOUT-CIRCUIT':'timeout_circuit_breaker','SOL-RELIABILITY-BACKGROUND-QUEUE':'background_queue',
 'SOL-RELIABILITY-CACHE-ASIDE':'cache_aside','SOL-SECURITY-APPLICATION-BOUNDARY':'application_boundary_security',
 'SOL-UX-VISUAL-REGRESSION':'visual_regression','SOL-UX-ACCESSIBILITY-RESPONSIVE':'accessibility_responsive',
 'SOL-UX-AGENT-USABILITY':'agent_usability_audit','SOL-UX-HUMAN-ACCEPTANCE':'risk_based_human_acceptance'}

def req(caps, decisions=None, excluded=()):
 return load_selection_request({'request_id':'V04-SYNTHETIC','schema_version':1,'capabilities':caps,
  'requirements':[{'requirement_id':'REQ','acceptance_criteria':[{'criterion_id':f'C{i}','capabilities':[c]} for i,c in enumerate(caps)]}],
  'explicit_decisions':decisions or {},'excluded_patterns':list(excluded)})

class ExpansionTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.reg=load_registry(ROOT/'registry.yaml')
 def test_counts_and_compatibility(self):
  self.assertEqual(len(self.reg.patterns),43)
  self.assertEqual(self.reg.library_version,'0.4.0')
  self.assertEqual(len(json.loads((ROOT/'ux-patterns/registry.yaml').read_text())['patterns']),92)
  self.assertTrue(set(EXPECTED)<=set(self.reg.patterns))
 def test_exact_card_selection_and_blocked_prerequisite(self):
  for pid,cap in EXPECTED.items():
   with self.subTest(pid=pid):
    p=self.reg.patterns[pid]; self.assertEqual(p.maturity,'DRAFT')
    a=select(req([cap]),self.reg).to_dict(); b=select(req([cap]),self.reg).to_dict()
    self.assertEqual(a,b); self.assertEqual([x['pattern_id'] for x in a['primary_patterns']],[pid]); self.assertFalse(any(a['authority'].values()))
    self.assertTrue(a['validation_obligations']); self.assertEqual(a['final_status'],'MISSING_PREREQUISITE')
    self.assertTrue(a['missing_prerequisites'])
    # False or absent prerequisites cannot be assumed from capability text.
    dec={z.removeprefix('decision:'):True for z in p.prerequisites if z.startswith('decision:')}
    ready=select(req([cap],dec),self.reg).to_dict(); self.assertFalse(ready['missing_prerequisites'])
    self.assertFalse(any(ready['authority'].values())); self.assertTrue(ready['selection_consumption']['human_review_required'])
    negative=select(req([cap],excluded=[pid]),self.reg).to_dict(); self.assertEqual(negative['final_status'],'NO_MATCH')
 def test_trivial_tasks_no_match(self):
  for cap in ('typo_fix','button_label_only','comment_formatting','copy_edit'):
   r=select(req([cap]),self.reg).to_dict();self.assertEqual(r['final_status'],'NO_MATCH'); self.assertEqual(r['primary_patterns'],[])
