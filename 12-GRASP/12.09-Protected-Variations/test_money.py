"""Тести до завдання 12.9."""

import unittest
from money import Money, FixedRates, CachedRates


class TestMoney(unittest.TestCase):

    def test_convert_currency(self):
        provider = FixedRates({"UAH": 1, "USD": 40})
        money = Money(400, "UAH")
        self.assertEqual(money.convert("USD", provider), 10)

    def test_cached_provider(self):
        source = FixedRates({"UAH": 1, "USD": 40})
        provider = CachedRates(source)
        money = Money(400, "UAH")

        money.convert("USD", provider)
        money.convert("USD", provider)

        self.assertEqual(provider.requests, 2)

    def test_unknown_currency(self):
        provider = FixedRates({"UAH": 1})
        money = Money(100, "UAH")

        with self.assertRaises(ValueError):
            money.convert("USD", provider)


if __name__ == "__main__":
    unittest.main()
