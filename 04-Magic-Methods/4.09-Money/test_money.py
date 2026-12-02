
"""Тести для класу Money."""

import unittest

from money import Money


class TestMoney(unittest.TestCase):

    def test_add(self):
        a = Money(1000, "UAH")
        b = Money(500, "UAH")

        self.assertEqual(a + b, Money(1500, "UAH"))

    def test_subtract(self):
        a = Money(1000, "UAH")
        b = Money(300, "UAH")

        self.assertEqual(a - b, Money(700, "UAH"))

    def test_multiply(self):
        self.assertEqual(Money(1000, "UAH") * 2, Money(2000, "UAH"))

    def test_sum(self):
        values = [
            Money(100, "UAH"),
            Money(200, "UAH"),
            Money(300, "UAH")
        ]

        self.assertEqual(sum(values), Money(600, "UAH"))

    def test_different_currency(self):
        a = Money(1000, "UAH")
        b = Money(500, "USD")

        with self.assertRaises(ValueError):
            a + b

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            Money(10.5, "UAH")

    def test_bool(self):
        self.assertTrue(bool(Money(100, "UAH")))
        self.assertFalse(bool(Money(0, "UAH")))


if __name__ == "__main__":
    unittest.main()
