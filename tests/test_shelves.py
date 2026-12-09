import unittest

from dockyard.shelves import shelf_label


class ShelvesTests(unittest.TestCase):
    def test_padding(self):
        self.assertEqual(shelf_label(3, 7), "A03-B07")

    def test_inclusive_bounds(self):
        self.assertEqual(shelf_label(1, 99), "A01-B99")
        self.assertEqual(shelf_label(99, 1), "A99-B01")

    def test_aisle_outside_range(self):
        for aisle in (0, 100):
            with self.subTest(aisle=aisle), self.assertRaises(ValueError):
                shelf_label(aisle, 5)

    def test_bin_number_outside_range(self):
        for bin_number in (0, 100):
            with self.subTest(bin_number=bin_number), self.assertRaises(ValueError):
                shelf_label(5, bin_number)
