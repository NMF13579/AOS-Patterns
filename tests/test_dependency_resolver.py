import unittest
from pathlib import Path

from pattern_selection.dependency_resolver import DependencyCycleError, expand_required_patterns
from pattern_selection.models import Registry, RegistryPattern
from pattern_selection.registry_loader import load_registry

ROOT = Path(__file__).resolve().parents[1]


class DependencyResolverTests(unittest.TestCase):
    def test_expands_required_patterns_transitively(self):
        registry = load_registry(ROOT / 'registry.yaml')
        resolution = expand_required_patterns(['SOL-IDENTITY-PASSWORD-RECOVERY'], registry)
        self.assertEqual(
            [item.pattern_id for item in resolution.ordered],
            [
                'SOL-CROSS-AUDIT-LOGGING',
                'SOL-CROSS-IDEMPOTENCY',
                'SOL-CROSS-RETRY',
                'SOL-MESSAGING-TRANSACTIONAL',
                'SOL-CROSS-RATE-LIMITING',
                'SOL-IDENTITY-SESSION-MANAGEMENT',
                'SOL-IDENTITY-PASSWORD-RECOVERY',
            ],
        )

    def test_cycle_detection(self):
        registry = Registry(
            library_id='TEST',
            library_version='0.0.1',
            registry_version='0.1.0',
            patterns={
                'A': RegistryPattern(pattern_id='A', version='1', category='x', selection_mode='primary', capabilities=['a'], required_patterns=['B'], path='a.md'),
                'B': RegistryPattern(pattern_id='B', version='1', category='x', selection_mode='primary', capabilities=['b'], required_patterns=['A'], path='b.md'),
            },
        )
        with self.assertRaises(DependencyCycleError):
            expand_required_patterns(['A'], registry)
