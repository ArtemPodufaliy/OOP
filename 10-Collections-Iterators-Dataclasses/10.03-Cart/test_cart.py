
import unittest

from task_10_3 import Cart


class TestCart(unittest.TestCase):

    def setUp(self):
        self.cart = Cart()

    def test_add_item(self):
        self.cart.add("Хліб", 25)
        self.assertEqual(self.cart.total(), 25)

    def test_add_several_items(self):
        self.cart.add("Хліб", 25)
        self.cart.add("Молоко", 40)
        self.assertEqual(self.cart.total(), 65)

    def test_remove_item(self):
        self.cart.add("Хліб", 25)
        self.cart.remove("Хліб")
        self.assertEqual(self.cart.total(), 0)

    def test_remove_missing_item(self):
        self.cart.remove("Телефон")
        self.assertEqual(self.cart.total(), 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            self.cart.add("Товар", -10)


if __name__ == "__main__":
    unittest.main()
