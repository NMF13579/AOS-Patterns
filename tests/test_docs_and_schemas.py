import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DocsAndSchemaTests(unittest.TestCase):
    def test_required_patterns_have_files(self):
        registry = json.loads((ROOT / 'registry.yaml').read_text(encoding='utf-8'))
        for entry in registry['patterns']:
            with self.subTest(entry=entry['pattern_id']):
                self.assertTrue((ROOT / entry['path']).exists(), entry['path'])

    def test_required_docs_exist(self):
        required = [
            'README.md','AGENTS.md','CONTRIBUTING.md','SECURITY.md','GOVERNANCE.md','library.yaml','registry.yaml',
            'docs/architecture.md','docs/pattern-authoring-guide.md','docs/selection-rules.md','docs/composition-rules.md','docs/maturity-model.md','docs/versioning.md','docs/provenance-policy.md','docs/license-decision.md','docs/aos-farm-integration-contract.md',
        ]
        for rel in required:
            with self.subTest(rel=rel):
                self.assertTrue((ROOT / rel).exists(), rel)
