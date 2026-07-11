import selectors
import unittest
from pathlib import Path

import pattern_selection

ROOT = Path(__file__).resolve().parents[1]


class PackageIdentityTests(unittest.TestCase):
    def test_standard_library_selectors_is_not_shadowed(self):
        self.assertTrue(str(Path(selectors.__file__).resolve()).endswith('selectors.py'))
        self.assertNotIn(str(ROOT / 'pattern_selection'), str(Path(selectors.__file__).resolve()))
        self.assertEqual(Path(pattern_selection.__file__).resolve().parent, ROOT / 'pattern_selection')
