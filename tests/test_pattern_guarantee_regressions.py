"""Regression checks for the five clarified DRAFT patterns.

Tests cover the library contract and its selection output, not product runtime.
"""
import json
import unittest
from pathlib import Path

from pattern_selection.models import normalize_token
from pattern_selection.registry_loader import load_registry, load_selection_request
from pattern_selection.selection_engine import select

ROOT = Path(__file__).resolve().parents[1]
AUDIT = 'SOL-CROSS-AUDIT-LOGGING'
IDEM = 'SOL-CROSS-IDEMPOTENCY'
RETRY = 'SOL-CROSS-RETRY'
MESSAGING = 'SOL-MESSAGING-TRANSACTIONAL'
TENANT = 'SOL-CROSS-TENANT-ISOLATION'
OFFLINE = 'SOL-DATA-OFFLINE-SYNC'

# Explicit, pattern-specific expectations: critical phrases in the corresponding
# machine fields and their counterpart in the human-readable body.
CASES = {
    IDEM: ('idempotency', (AUDIT,), 7, 2, {
        'required_invariants': ('Reject changed significant data', 'atomically commit effect',
                                'exclusive ownership', 'external effects'),
        'required_validation': ('concurrent same-key requests', 'interruption before commit',
                                'lost response after commit', 'revoked requester'),
        'conditional_validation': ('unknown external outcome',),
    }),
    RETRY: ('retry', (AUDIT,), 6, 2, {
        'required_invariants': ('total attempts including initial try', 'elapsed time/deadline',
                                'one policy owns the budget', 'timeout may follow',
                                'does not prove an unknown effect failed'),
        'required_validation': ('no repeat without reconciliation', 'no further dispatch across layers'),
        'conditional_validation': ('persistent retry retains count, deadline and delay',),
    }),
    MESSAGING: ('transactional_messaging', (IDEM, RETRY, AUDIT), 5, 2, {
        'required_invariants': ('one logical notification', 'event/purpose/recipient/channel',
                                'provider acceptance', 'evidenced delivery', 'persist its intent atomically'),
        'required_validation': ('legitimate distinct recipient', 'lost provider response', 'verified safe replay'),
        'conditional_validation': ('rollback leaves neither committed', 'intent recoverable after commit'),
    }),
    TENANT: ('tenant_isolation', (), 4, 3, {
        'required_invariants': ('актуальное членство', 'локальные ID повторяются', 'после фиксации отзыва'),
        'required_security': ('актуальная проверка до выдачи', 'организацию и область видимости'),
        'required_validation': ('Угаданный чужой ID', 'после отзыва/понижения роли', 'другое членство сохраняется'),
        'conditional_validation': ('запись/удаление', 'поиск, экспорт, файлы, кэш или фоновые задачи'),
    }),
    OFFLINE: ('offline_sync', (), 5, 1, {
        'required_invariants': ('несовпадающий повтор отклонён', 'фиксируются атомарно',
                                'до записи и выдачи прежнего результата', 'позднее подтверждение'),
        'required_security': ('разделены по аккаунту/организации', 'После известного отзыва',
                              'Без сети мгновенный отзыв не обещается'),
        'required_validation': ('потеря ответа после commit', 'несовпадающий повтор',
                                'конфликт и черновик сохранены', 'после известного отказа',
                                'Другой аккаунт'),
    }),
}
HEADINGS = {
    'required_invariants': 'Инварианты',
    'required_security': 'Security',
    'required_validation': 'Проверки',
    'conditional_validation': 'Проверки',
}

def body_section(p, field):
    marker = '## ' + HEADINGS[field] + '\n'
    return p.body.split(marker, 1)[1].split('\n## ', 1)[0]


class PatternGuaranteeRegressions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = load_registry(ROOT / 'registry.yaml')
        cls.entries = {x['pattern_id']: x for x in
                       json.loads((ROOT / 'registry.yaml').read_text())['patterns']}
        cls.sources = {x['source_id'] for x in
                       json.loads((ROOT / 'provenance/sources.yaml').read_text())['sources']}

    def check_pattern(self, pid):
        cap, dependencies, required, conditional, fields = CASES[pid]
        p = self.registry.patterns[pid]
        self.assertEqual(p.version, '0.1.1')
        self.assertEqual(p.maturity, 'DRAFT')
        self.assertEqual(p.status, 'DRAFT')
        self.assertEqual(p.required_patterns, dependencies)
        self.assertEqual(self.entries[pid]['version'], p.version)
        self.assertEqual(tuple(self.entries[pid]['source_ids']), p.source_ids)
        self.assertEqual(tuple(p.frontmatter['sources']), p.source_ids)
        self.assertTrue(set(p.source_ids).issubset(self.sources))
        for field, phrases in fields.items():
            contents = p.frontmatter[field]
            for phrase in phrases:
                with self.subTest(field=field, phrase=phrase):
                    self.assertTrue(any(phrase in item for item in contents), (pid, field, phrase))
                    self.assertIn(phrase, body_section(p, field))

        req = {'request_id': 'CARD-GUARANTEE-' + cap, 'schema_version': 1,
               'capabilities': [cap],
               'requirements': [{'requirement_id': 'REQ', 'acceptance_criteria': [
                   {'criterion_id': 'C', 'capabilities': [cap]}]}]}
        r = select(load_selection_request(req), self.registry).to_dict()
        self.assertEqual(r, select(load_selection_request(req), self.registry).to_dict())
        self.assertEqual(r['final_status'], 'MISSING_PREREQUISITE')
        self.assertEqual([x['pattern_id'] for x in r['primary_patterns']], [pid])
        self.assertEqual({x['pattern_id'] for x in r['required_patterns']}, set(dependencies))
        self.assertFalse(any(r['authority'].values()))
        self.assertEqual(r['selection_consumption']['execution_action'], 'NOT_AUTHORIZED')
        actual = [v for v in r['validation_obligations'] if v['required_by_patterns'] == [pid]]
        self.assertEqual(len(actual), required + conditional)
        self.assertEqual([v['blocking'] for v in actual], [True] * required + [False] * conditional)
        self.assertEqual([v['description'] for v in actual],
                         list(p.required_validation) + list(p.conditional_validation))
        self.assertTrue(all(v['matched_criteria'] == ['C'] for v in actual))
        self.assertEqual(len({v['validation_id'] for v in r['validation_obligations']}),
                         len(r['validation_obligations']))
        excluded = select(load_selection_request({**req, 'excluded_patterns': [pid]}),
                          self.registry).to_dict()
        self.assertEqual(excluded['final_status'], 'NO_MATCH')
        self.assertFalse(any(excluded['authority'].values()))

    def test_idempotency_atomicity_and_replay(self):
        self.check_pattern(IDEM)

    def test_retry_shared_budget_and_unknown_outcome(self):
        self.check_pattern(RETRY)

    def test_messaging_logical_identity_and_delivery_boundary(self):
        self.check_pattern(MESSAGING)

    def test_tenant_current_authorization_and_secondary_paths(self):
        self.check_pattern(TENANT)

    def test_offline_persistent_scoped_operation_and_revocation(self):
        self.check_pattern(OFFLINE)

    def test_catalog_identity_and_counts_unchanged(self):
        self.assertEqual(self.registry.library_version, '0.4.0')
        self.assertEqual(len(self.registry.patterns), 43)
        self.assertEqual(len(json.loads((ROOT / 'ux-patterns/registry.yaml').read_text())['patterns']), 92)
