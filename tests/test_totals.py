import unittest

from dockyard.totals import sum_cents


class TotalsTests(unittest.TestCase):
    def test_sums_iterator(self):
        self.assertEqual(sum_cents(iter((125, -25, 5))), 105)

    def test_empty_iterator(self):
        self.assertEqual(sum_cents(iter(())), 0)
