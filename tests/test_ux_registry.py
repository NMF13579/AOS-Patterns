import unittest
from pathlib import Path

from ux_knowledge.registry_loader import load_ux_registry

ROOT = Path(__file__).resolve().parents[1]

class UXRegistryTests(unittest.TestCase):
    def test_load_registry(self):
        registry = load_ux_registry(ROOT / 'ux-patterns/registry.yaml', ROOT / 'registry.yaml')
        self.assertIn('UX-PAGE-SIGN-IN', registry.patterns)
        self.assertIn('UX-FLOW-PASSWORD-RECOVERY', registry.patterns)
        self.assertIn('SOL-IDENTITY-PASSWORD-RECOVERY', registry.solution_links)
