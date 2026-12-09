import unittest

from dockyard.references import normalize_reference


class ReferenceTests(unittest.TestCase):
    def test_strips_surrounding_whitespace(self):
        self.assertEqual(normalize_reference(" \tAB-123\n "), "AB-123")

    def test_uppercases_ascii_letters(self):
        self.assertEqual(normalize_reference("aBc-123"), "ABC-123")

    def test_rejects_empty_reference(self):
        for value in ("", " \t\n "):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    normalize_reference(value)

    def test_rejects_invalid_characters(self):
        for value in ("AB 123", "AB_123", "AB–123", "AB-١٢٣", "ſ-123", "ß-123"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    normalize_reference(value)
