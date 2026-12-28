import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pattern_selection import cli as sol_cli
from pattern_selection.registry_loader import (_load_pattern_from_path, RegistryLoaderError, load_registry, load_selection_request)
from pattern_selection.selection_engine import select
from pattern_selection.models import normalize_token
from ux_knowledge import cli as ux_cli
from ux_knowledge.registry_loader import _safe_path, UXRegistryLoaderError
from ux_knowledge.review_engine import review_from_paths

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / 'registry.yaml'
UX = ROOT / 'ux-patterns/registry.yaml'

class CompletionRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry(REG)

    def request(self, caps, decisions=None, unknowns=None):
        return {'request_id':'REGRESSION','schema_version':1,'capabilities':caps,
                'requirements':[{'requirement_id':'REQ','acceptance_criteria':[
                    {'criterion_id':f'C{i}','capabilities':[c]} for i,c in enumerate(caps)]}],
                'explicit_decisions':decisions or {},'unknowns':unknowns or []}

    def result(self, req):
        return select(load_selection_request(req), self.registry).to_dict()

    def test_direct_idempotency_not_evidence_of_prerequisites(self):
        report=self.result(self.request(['idempotency']))
        self.assertEqual(report['final_status'],'MISSING_PREREQUISITE')
        self.assertEqual(report['unmatched_capabilities'],[])
        self.assertEqual([p['pattern_id'] for p in report['primary_patterns']],['SOL-CROSS-IDEMPOTENCY'])
        self.assertEqual([p['pattern_id'] for p in report['required_patterns']],['SOL-CROSS-AUDIT-LOGGING'])
        self.assertTrue(report['missing_prerequisites'])
        self.assertFalse(any(report['authority'].values()))

    def test_direct_cross_exact_boolean_and_unknown(self):
        decisions={f'{pid}:{normalize_token(v)}':True for pid in ('SOL-CROSS-IDEMPOTENCY','SOL-CROSS-AUDIT-LOGGING') for v in self.registry.patterns[pid].prerequisites}
        r=self.result(self.request(['idempotency'],decisions));self.assertFalse(r['missing_prerequisites'])
        k=next(iter(decisions))
        for value in (False, 1, 'true', None):
            self.assertEqual(self.result(self.request(['idempotency'],{**decisions,k:value}))['final_status'],'MISSING_PREREQUISITE')
        self.assertEqual(self.result(self.request(['idempotency'],decisions,[k]))['final_status'],'MISSING_PREREQUISITE')

    def test_mixed_criterion_and_no_unrelated_patterns(self):
        req=self.request(['input_validation','idempotency']);req['requirements'][0]['acceptance_criteria']=[{'criterion_id':'both','capabilities':['input_validation','idempotency']}]
        r=self.result(req);self.assertEqual(r['unmatched_capabilities'],[])
        self.assertEqual(r['coverage'][0]['gaps'],[])
        self.assertEqual({p['pattern_id'] for p in r['primary_patterns']},{'SOL-CROSS-INPUT-VALIDATION','SOL-CROSS-IDEMPOTENCY'})
        self.assertEqual(r['final_status'],'MISSING_PREREQUISITE')

    def test_cross_selection_respects_exclusion(self):
        req=self.request(['idempotency']);req['excluded_patterns']=['SOL-CROSS-IDEMPOTENCY']
        self.assertEqual(self.result(req)['final_status'],'NO_MATCH')
        self.assertEqual(self.result(self.request(['copy_edit']))['final_status'],'NO_MATCH')

    def test_path_guards_component_and_symlink(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td).resolve();root=base/'allowed';root.mkdir();sibling=base/'allowed-other';sibling.mkdir()
            (root/'link').symlink_to(sibling,target_is_directory=True)
            (root/'internal').mkdir();(root/'alias').symlink_to(root/'internal',target_is_directory=True)
            for mod in (sol_cli,ux_cli):
                with patch.object(mod,'ALLOWED_OUTPUT_ROOTS',[root]):
                    self.assertEqual(mod._safe_output_path(root/'valid.json'),root/'valid.json')
                    for bad in (sibling/'out.json',root/'link/out.json',root/'alias/out.json',root/'../allowed-other/out.json'):
                        with self.assertRaises(SystemExit) as e:mod._safe_output_path(bad)
                        self.assertEqual(e.exception.code,50)
            for rel in ('link/out.json','alias/out.json','../allowed-other/out.json'):
                with self.assertRaises(UXRegistryLoaderError):_safe_path(root,rel)
                with self.assertRaises(RegistryLoaderError):_load_pattern_from_path(root,rel)

    def test_symlink_output_root_denied(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td).resolve();root=base/'real';root.mkdir();alias=base/'allowed';alias.symlink_to(root,target_is_directory=True)
            for mod in (sol_cli,ux_cli):
                with patch.object(mod,'ALLOWED_OUTPUT_ROOTS',[alias]):
                    with self.assertRaises(SystemExit):mod._safe_output_path(alias/'out.json')

    def ux_review(self, changes, registry=UX, solution=REG):
        data=json.loads((ROOT/'examples/ux-review/password-recovery-complete.yaml').read_text());data.update(changes)
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'request.json';p.write_text(json.dumps(data));return review_from_paths(p,registry,solution).to_dict()

    def test_ux_version_mismatch_and_absent(self):
        for version in ('999.0.0','',None):
            r=self.ux_review({'library_version':version});self.assertEqual(r['review_status'],'INVALID_REQUEST');self.assertEqual(r['library_version'],'0.5.0')
        self.assertEqual(self.ux_review({'library_version':'0.5.0'})['review_status'],'REVIEW_COMPLETE')

    def test_known_unlinked_is_unknown_not_invalid_or_pass(self):
        r=self.ux_review({'selected_solution_patterns':['SOL-IDENTITY-SESSION-MANAGEMENT']})
        self.assertEqual(r['review_status'],'UNKNOWN_BLOCKED');self.assertEqual(r['unknowns'][0]['pattern_id'],'SOL-IDENTITY-SESSION-MANAGEMENT');self.assertFalse(any(r['authority'].values()))
        r=self.ux_review({'selected_solution_patterns':['SOL-NONEXISTENT']});self.assertEqual(r['review_status'],'INVALID_REQUEST')
        r=self.ux_review({'selected_solution_patterns':['SOL-IDENTITY-PASSWORD-RECOVERY','SOL-IDENTITY-SESSION-MANAGEMENT'],'pages':[],'journeys':[]});self.assertEqual(r['review_status'],'UNKNOWN_BLOCKED');self.assertTrue(r['suggestions']);self.assertTrue(r['unknowns'])

    def test_registry_version_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'registry.yaml';data=json.loads(REG.read_text());data['registry_version']='0.2.0';p.write_text(json.dumps(data));r=self.ux_review({},solution=p)
            self.assertEqual(r['review_status'],'INVALID_UX_LIBRARY');self.assertEqual(r['library_version'],'UNKNOWN')

    def test_same_version_different_snapshot_denied(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'registry.yaml';p.write_bytes(REG.read_bytes())
            self.assertEqual(self.ux_review({},solution=p)['review_status'],'INVALID_UX_LIBRARY')
            with self.assertRaises(RegistryLoaderError):load_registry(p)

    def test_registry_library_identity_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td);p=base/'registry.yaml';data=json.loads(REG.read_text());data['registry_version']='0.2.0';p.write_text(json.dumps(data));(base/'library.yaml').write_bytes((ROOT/'library.yaml').read_bytes())
            with self.assertRaises(RegistryLoaderError):load_registry(p)

    def temporary_snapshot(self, td):
        root=Path(td)/'snapshot';root.mkdir()
        for name in ('patterns','ux-patterns'):
            shutil.copytree(ROOT/name,root/name)
        for name in ('registry.yaml','library.yaml'):
            shutil.copy2(ROOT/name,root/name)
        return root

    def test_swapped_sol_registry_card_paths_refused(self):
        with tempfile.TemporaryDirectory() as td:
            root=self.temporary_snapshot(td);p=root/'registry.yaml';data=json.loads(p.read_text());a,b=data['patterns'][:2];a['path'],b['path']=b['path'],a['path'];p.write_text(json.dumps(data))
            with self.assertRaises(RegistryLoaderError):load_registry(p)
            self.assertEqual(self.ux_review({},registry=root/'ux-patterns/registry.yaml',solution=p)['review_status'],'INVALID_UX_LIBRARY')

    def test_mismatched_sol_registry_card_version_or_maturity_refused(self):
        with tempfile.TemporaryDirectory() as td:
            root=self.temporary_snapshot(td);p=root/'registry.yaml';original=json.loads(p.read_text())
            for key,value in [('version','9.0.0'),('maturity','PRODUCTION_REFERENCED')]:
                data=json.loads(json.dumps(original));data['patterns'][0][key]=value;p.write_text(json.dumps(data))
                with self.assertRaises(RegistryLoaderError):load_registry(p)

    def test_mismatched_ux_card_identity_refused(self):
        with tempfile.TemporaryDirectory() as td:
            root=self.temporary_snapshot(td);p=root/'ux-patterns/registry.yaml';original=json.loads(p.read_text())
            for key,value in [('ux_pattern_id','UX-NONEXISTENT'),('version','9.0.0'),('maturity','PRODUCTION_REFERENCED')]:
                data=json.loads(json.dumps(original));data['patterns'][0][key]=value;p.write_text(json.dumps(data))
                self.assertEqual(self.ux_review({},registry=p,solution=root/'registry.yaml')['review_status'],'INVALID_UX_LIBRARY')

    def test_symlink_library_and_registries_refused_even_when_bytes_match(self):
        with tempfile.TemporaryDirectory() as td:
            root=self.temporary_snapshot(td)
            for rel in ('library.yaml','registry.yaml','ux-patterns/registry.yaml'):
                p=root/rel;original=p.read_bytes();outside=Path(td)/'foreign.yaml';outside.write_bytes(original);p.unlink();p.symlink_to(outside)
                if rel != 'ux-patterns/registry.yaml':
                    with self.assertRaises(RegistryLoaderError):load_registry(root/'registry.yaml')
                self.assertEqual(self.ux_review({},registry=root/'ux-patterns/registry.yaml',solution=root/'registry.yaml')['review_status'],'INVALID_UX_LIBRARY')
                p.unlink();p.write_bytes(original)

    def test_both_registry_symlinks_to_same_foreign_snapshot_refused(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td);(base/'a').mkdir();(base/'b').mkdir();root=self.temporary_snapshot(base/'a');foreign=self.temporary_snapshot(base/'b')
            for rel in ('registry.yaml','ux-patterns/registry.yaml'):
                p=root/rel;p.unlink();p.symlink_to(foreign/rel)
            self.assertEqual(self.ux_review({},registry=root/'ux-patterns/registry.yaml',solution=root/'registry.yaml')['review_status'],'INVALID_UX_LIBRARY')

if __name__=='__main__':unittest.main()
