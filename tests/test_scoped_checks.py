import json
import unittest
from pathlib import Path

from pattern_selection.registry_loader import load_registry, load_selection_request
from pattern_selection.selection_engine import select

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / 'examples' / 'selection'


def example(name):
    return json.loads((EXAMPLES / (name + '.json')).read_text(encoding='utf-8'))


class ScopedChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry(ROOT / 'registry.yaml')

    def report(self, data):
        return select(load_selection_request(data), self.registry).to_dict()

    def test_examples_are_deterministic_and_advisory(self):
        seen = set()
        for name in ('hospify-read', 'eq-write', 'plan-upgrade', 'cogitor-service', 'service-boundaries'):
            data = example(name)
            report = self.report(data)
            self.assertEqual(report, self.report(data))
            self.assertEqual(report['final_status'], 'SELECTION_COMPLETE_WITH_DECISIONS')
            self.assertFalse(any(report['authority'].values()))
            self.assertEqual(report['selection_consumption']['execution_action'], 'NOT_AUTHORIZED')
            self.assertFalse(report['required_patterns'])
            for row in report['coverage']:
                self.assertEqual(row['planning_status'], 'PLANNED')
                self.assertEqual(len(row['matched_patterns']), 1)
                pid = row['matched_patterns'][0]
                seen.add(pid)
                checks = [v for v in report['validation_obligations']
                          if v['validation_id'] in row['validation_obligations']]
                # Tenant Isolation 0.1.1 adds two required and two conditional
                # checks. Keep the original fixed cardinality for the other cards.
                expected = ([True] * 4 + [False] * 3
                            if pid == 'SOL-CROSS-TENANT-ISOLATION'
                            else [True, True, False])
                self.assertEqual([v['blocking'] for v in checks], expected)
                for check in checks:
                    self.assertEqual(check['matched_criteria'], [row['criterion_id']])
                    self.assertEqual(check['required_by_patterns'], [pid])
        self.assertEqual(len(seen), 8)

    def test_every_new_prerequisite_needs_an_unambiguous_boolean(self):
        for name in ('hospify-read', 'plan-upgrade', 'cogitor-service', 'service-boundaries'):
            for key in example(name)['explicit_decisions']:
                for value in (False, None, 'true', 1, True):
                    data = example(name)
                    data['explicit_decisions'][key] = value
                    if value is True:
                        data['unknowns'] = [key]
                    self.assertEqual(self.report(data)['final_status'], 'MISSING_PREREQUISITE', key)
                data = example(name)
                del data['explicit_decisions'][key]
                self.assertEqual(self.report(data)['final_status'], 'MISSING_PREREQUISITE')

    def test_separate_requirements_do_not_inherit_unrelated_dependencies(self):
        data = load_selection_request(EXAMPLES / 'password-recovery-request.yaml').to_dict()
        added = example('hospify-read')
        data['requirements'] += added['requirements']
        data['capabilities'] += added['capabilities']
        data['explicit_decisions'].update(added['explicit_decisions'])
        report = self.report(data)
        self.assertEqual(len(report['primary_patterns']), 3)
        self.assertEqual(len(report['required_patterns']), 6)
        for p in report['primary_patterns']:
            password = p['pattern_id'] == 'SOL-IDENTITY-PASSWORD-RECOVERY'
            self.assertEqual(p['matched_requirements'], ['REQ-AUTH-001' if password else 'SYN-hospify-read'])
        for check in report['validation_obligations']:
            pid = check['required_by_patterns'][0]
            if pid not in ('SOL-CROSS-TENANT-ISOLATION', 'SOL-DOMAIN-RULE-PARITY'):
                self.assertIn('REQ-AUTH-001.1', check['matched_criteria'])
                self.assertFalse(any(x.startswith('SYN-') for x in check['matched_criteria']))

    def test_partial_and_absent_coverage(self):
        data = example('hospify-read')
        items = data['requirements'][0]['acceptance_criteria']
        items[0]['capabilities'].append('unsupported')
        items.append({'criterion_id': 'other', 'capabilities': ['unsupported']})
        data['capabilities'].append('unsupported')
        rows = self.report(data)['coverage']
        self.assertEqual(rows[0]['planning_status'], 'PARTIALLY_PLANNED')
        self.assertEqual(rows[0]['gaps'], ['unsupported'])
        self.assertEqual(rows[-1]['planning_status'], 'UNPLANNED')
        self.assertFalse(rows[-1]['validation_obligations'])

    def test_duplicate_or_blank_criterion_is_invalid(self):
        data = example('hospify-read')
        items = data['requirements'][0]['acceptance_criteria']
        for cid in (items[0]['criterion_id'], ' '):
            items[1]['criterion_id'] = cid
            self.assertEqual(self.report(data)['final_status'], 'INVALID_REQUEST')

    def test_ordinary_edit_has_no_match(self):
        data = example('hospify-read')
        data['capabilities'] = ['copy_edit']
        for row in data['requirements'][0]['acceptance_criteria']:
            row['capabilities'] = ['copy_edit']
        self.assertEqual(self.report(data)['final_status'], 'NO_MATCH')

    def test_conflicting_composition_never_authorizes_work(self):
        data = load_selection_request(EXAMPLES / 'bulk-messaging.yaml').to_dict()
        other = load_selection_request(EXAMPLES / 'transactional-payment-notification.yaml').to_dict()
        data['capabilities'] += other['capabilities']
        data['requirements'] += other['requirements']
        report = self.report(data)
        self.assertEqual(report['final_status'], 'PATTERN_CONFLICT')
        self.assertFalse(any(report['authority'].values()))

    def test_equal_wording_does_not_merge_distinct_checks(self):
        from dataclasses import replace
        patterns = dict(self.registry.patterns)
        first = patterns['SOL-CROSS-TENANT-ISOLATION']
        second = patterns['SOL-DOMAIN-RULE-PARITY']
        text = first.required_validation[0]
        patterns[second.pattern_id] = replace(second, conditional_validation=(text,))
        registry = replace(self.registry, patterns=patterns)
        report = select(load_selection_request(example('hospify-read')), registry).to_dict()
        checks = [v for v in report['validation_obligations'] if v['description'] == text]
        self.assertEqual(len({v['validation_id'] for v in checks}), 2)
        self.assertEqual({v['blocking'] for v in checks}, {True, False})
        self.assertNotEqual(checks[0]['matched_criteria'], checks[1]['matched_criteria'])
