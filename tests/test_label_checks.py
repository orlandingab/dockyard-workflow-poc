import unittest

from dockyard.label_checks import invalid_label_reason


class LabelChecksTests(unittest.TestCase):
    def test_empty_label(self):
        self.assertEqual(invalid_label_reason(""), "empty")

    def test_whitespace_only_label(self):
        self.assertEqual(invalid_label_reason("   "), "empty")

    def test_label_at_length_limit(self):
        self.assertIsNone(invalid_label_reason(" 1234567890123456 "))

    def test_label_over_length_limit(self):
        self.assertEqual(invalid_label_reason(" 12345678901234567 "), "too_long")
