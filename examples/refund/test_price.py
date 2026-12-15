import unittest

from price import format_price


class PriceTests(unittest.TestCase):
    def test_charge(self):
        self.assertEqual(format_price(1250), "12.50")

    def test_zero(self):
        self.assertEqual(format_price(0), "0.00")
