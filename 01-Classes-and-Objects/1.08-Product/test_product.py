
"""Тести до задачі 1.8."""
import unittest

from ch01_classes.product import Product


class TestProduct(unittest.TestCase):
    """Тести класу Product."""

    def test_initial_price(self):
        """Перевірка початкової ціни."""
        p = Product("Телефон", 10000, 2)
        self.assertEqual(p.total(), 20000)

    def test_discount(self):
        """Перевірка знижки."""
        p = Product("Телефон", 10000, 2)
        p.set_discount(10)
        self.assertEqual(p.final_price(), 9000)

    def test_total_after_discount(self):
        """Загальна сума зі знижкою."""
        p = Product("Телефон", 10000, 2)
        p.set_discount(10)
        self.assertEqual(p.total(), 18000)


if __name__ == "__main__":
    unittest.main()
