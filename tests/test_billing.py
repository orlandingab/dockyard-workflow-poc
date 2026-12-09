import unittest

from dockyard.billing import cents_to_label


class BillingTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(cents_to_label(0), "0.00")

    def test_whole_and_fractional(self):
        self.assertEqual(cents_to_label(125), "1.25")

    def test_padding(self):
        self.assertEqual(cents_to_label(105), "1.05")
