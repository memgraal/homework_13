import unittest
from tags import normalize_tag


class TagTests(unittest.TestCase):
    def test_uppercase(self):
        self.assertEqual(normalize_tag("PYTHON"), "python")

    def test_ready_tag(self):
        self.assertEqual(normalize_tag("git"), "git")

    def test_trims_outer_whitespace(self) -> None:
        self.assertEqual(normalize_tag(" \tPython  Tools\n "), "python  tools")

    def test_rejects_whitespace_only_tag(self) -> None:
        with self.assertRaises(ValueError):
            normalize_tag(" \t\n ")
