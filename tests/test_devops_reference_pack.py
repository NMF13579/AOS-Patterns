import json
from pathlib import Path
import unittest

BASE = Path(__file__).resolve().parents[1]


class TestDevOpsReferencePack(unittest.TestCase):
    def test_pack_files_exist(self):
        required = [
            BASE / 'docs/devops/README.md',
            BASE / 'docs/devops/01-devops-overview.md',
            BASE / 'docs/devops/02-safe-operating-principles.md',
            BASE / 'docs/devops/03-deployment-and-release.md',
            BASE / 'docs/devops/04-monitoring-and-observability.md',
            BASE / 'docs/devops/05-backup-and-recovery.md',
            BASE / 'docs/devops/06-incidents-and-triage.md',
            BASE / 'docs/devops/07-cloud-docker-and-ci.md',
            BASE / 'docs/devops/08-non-programmer-user-guidance.md',
            BASE / 'docs/devops/09-runbooks-and-checklists.md',
            BASE / 'docs/devops/10-common-user-scenarios.md',
            BASE / 'docs/devops/11-resources.md',
            BASE / 'docs/devops/12-cloud-provider-and-networking.md',
            BASE / 'docs/devops/13-databases-and-data-safety.md',
            BASE / 'docs/devops/14-security-secrets-and-access.md',
            BASE / 'docs/devops/15-capacity-cost-and-scaling.md',
            BASE / 'docs/devops/16-agent-playbook.md',
            BASE / 'docs/devops/17-glossary.md',
            BASE / 'section-manifests/devops.yaml',
            BASE / 'schemas/devops-request.schema.json',
            BASE / 'schemas/devops-report.schema.json',
            BASE / 'fixtures/devops/positive/example.json',
            BASE / 'fixtures/devops/negative/example.json',
        ]
        missing = [str(p) for p in required if not p.exists()]
        self.assertEqual(missing, [], missing)

    def test_schemas_parse(self):
        for rel in ['schemas/devops-request.schema.json', 'schemas/devops-report.schema.json']:
            path = BASE / rel
            with path.open('r', encoding='utf-8') as f:
                json.load(f)

    def test_readme_mentions_non_programmer_support(self):
        text = (BASE / 'docs/devops/README.md').read_text(encoding='utf-8')
        self.assertIn('not programmers', text)
        self.assertIn('plain-language', text)


if __name__ == '__main__':
    unittest.main()
