
"""Тести класу Money."""

import unittest

from money import Money


class TestMoney(unittest.TestCase):
    """Перевірка роботи класу Money."""

    def test_create_money(self):
        money = Money(1250)
        self.assertEqual(money.kopiyky, 1250)

    def test_from_float(self):
        money = Money.from_float(12.50)
        self.assertEqual(money.kopiyky, 1250)

    def test_from_string(self):
        money = Money.from_string("25.75")
        self.assertEqual(money.kopiyky, 2575)

    def test_to_float(self):
        money = Money(1250)
        self.assertEqual(money.to_float(), 12.5)

    def test_string_format(self):
        money = Money(1250)
        self.assertEqual(str(money), "12.50 грн")

    def test_zero(self):
        money = Money(0)
        self.assertEqual(str(money), "0.00 грн")

    def test_invalid_string(self):
        with self.assertRaises(ValueError):
            Money.from_string("12.5")

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            Money(12.5)


if __name__ == "__main__":
    unittest.main()
