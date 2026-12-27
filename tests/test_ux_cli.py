import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class UXCLITests(unittest.TestCase):
    def test_help(self):
        proc = subprocess.run([sys.executable, '-m', 'ux_knowledge.cli', '--help'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn('review', proc.stdout)

    def test_json_stdout(self):
        proc = subprocess.run([
            sys.executable, '-m', 'ux_knowledge.cli', 'review',
            '--request', 'examples/ux-review/password-recovery-incomplete.yaml',
            '--ux-registry', 'ux-patterns/registry.yaml',
            '--solution-registry', 'registry.yaml',
            '--json'
        ], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 10, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload['review_status'], 'REVIEW_COMPLETE_WITH_SUGGESTIONS')
        self.assertFalse(payload['authority']['approval_granted'])
