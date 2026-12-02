
"""Тести класу Pizza."""

import unittest

from pizza import Pizza


class TestPizza(unittest.TestCase):
    """Перевірка роботи класу Pizza."""

    def test_default_size(self):
        pizza = Pizza()
        self.assertEqual(pizza.size, 30)

    def test_add_topping(self):
        pizza = Pizza()
        pizza.add("Сир")
        self.assertEqual(pizza.toppings, ["Сир"])

    def test_chaining(self):
        pizza = Pizza()
        result = pizza.add("Сир").add("Гриби")

        self.assertIs(result, pizza)
        self.assertEqual(len(pizza.toppings), 2)

    def test_price(self):
        pizza = Pizza(30)
        pizza.add("Сир")
        self.assertEqual(pizza.price(), 160)

    def test_independent_toppings(self):
        pizza1 = Pizza()
        pizza2 = Pizza()

        pizza1.add("Сир")

        self.assertEqual(pizza1.toppings, ["Сир"])
        self.assertEqual(pizza2.toppings, [])

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            Pizza(0)

    def test_invalid_topping(self):
        with self.assertRaises(ValueError):
            Pizza().add("")


if __name__ == "__main__":
    unittest.main()
