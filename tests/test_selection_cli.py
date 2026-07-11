import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUEST = ROOT / 'examples/selection/password-recovery-request.yaml'
EMPTY_REQUEST = ROOT / 'fixtures/selection/negative/requests/empty-request.request.json'
REGISTRY = ROOT / 'registry.yaml'


class SelectionCLITests(unittest.TestCase):
    def test_help_does_not_run_engine(self):
        proc = subprocess.run([sys.executable, '-m', 'pattern_selection.cli', '--help'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn('select', proc.stdout)

    def test_json_stdout(self):
        proc = subprocess.run([sys.executable, '-m', 'pattern_selection.cli', 'select', '--request', str(REQUEST), '--registry', str(REGISTRY), '--json'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 10, proc.stdout + proc.stderr)
        self.assertEqual(json.loads(proc.stdout)['final_status'], 'SELECTION_COMPLETE_WITH_DECISIONS')

    def test_empty_request_is_structured_invalid_request(self):
        proc = subprocess.run([sys.executable, '-m', 'pattern_selection.cli', 'select', '--request', str(EMPTY_REQUEST), '--registry', str(REGISTRY), '--json'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 30, proc.stdout + proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload['final_status'], 'INVALID_REQUEST')
        self.assertEqual(payload['error_code'], 'EMPTY_REQUEST')
        self.assertEqual(payload['message'], 'empty request')
