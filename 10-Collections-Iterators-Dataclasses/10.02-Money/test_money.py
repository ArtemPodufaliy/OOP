
import unittest
from decimal import Decimal

from task_10_2 import Money


class TestMoney(unittest.TestCase):

    def test_create_money(self):
        money = Money(Decimal("100.50"), "UAH")
        self.assertEqual(money.amount, Decimal("100.50"))
        self.assertEqual(money.currency, "UAH")

    def test_add_money(self):
        money1 = Money(Decimal("100"), "UAH")
        money2 = Money(Decimal("50"), "UAH")

        result = money1.add(money2)

        self.assertEqual(result.amount, Decimal("150"))

    def test_different_currency(self):
        money1 = Money(Decimal("100"), "UAH")
        money2 = Money(Decimal("50"), "USD")

        with self.assertRaises(ValueError):
            money1.add(money2)

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            Money(Decimal("-10"), "UAH")

    def test_empty_currency(self):
        with self.assertRaises(ValueError):
            Money(Decimal("10"), "")


if __name__ == "__main__":
    unittest.main()

