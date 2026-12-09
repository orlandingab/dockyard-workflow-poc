import unittest

from dockyard.billing import cents_to_label


class BillingTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(cents_to_label(0), "0.00")

    def test_whole_and_fractional(self):
        self.assertEqual(cents_to_label(125), "1.25")

    def test_padding(self):
        self.assertEqual(cents_to_label(105), "1.05")

    def test_negative_amounts(self):
        for cents, expected in ((-1, "-0.01"), (-100, "-1.00"), (-125, "-1.25")):
            with self.subTest(cents=cents):
                self.assertEqual(cents_to_label(cents), expected)
