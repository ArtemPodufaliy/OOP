
"""Тести для платіжних методів."""

import unittest

from payments import Card, PayPal, Crypto, cheapest


class TestPayments(unittest.TestCase):

    def test_card(self):
        charged, fee = Card().pay(1000)

        self.assertAlmostEqual(fee, 15)
        self.assertAlmostEqual(charged, 1015)

    def test_paypal(self):
        charged, fee = PayPal().pay(1000)

        self.assertAlmostEqual(fee, 35)
        self.assertAlmostEqual(charged, 1035)

    def test_crypto(self):
        charged, fee = Crypto().pay(1000)

        self.assertAlmostEqual(fee, 5)
        self.assertAlmostEqual(charged, 1005)

    def test_cheapest(self):
        methods = [Card(), PayPal(), Crypto()]

        self.assertIsInstance(cheapest(methods, 1000), Crypto)

    def test_zero_amount(self):
        charged, fee = Card().pay(0)

        self.assertEqual(charged, 0)
        self.assertEqual(fee, 0)

    def test_empty_methods(self):
        self.assertIsNone(cheapest([], 1000))

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            Card().pay(-100)


if __name__ == "__main__":
    unittest.main()
