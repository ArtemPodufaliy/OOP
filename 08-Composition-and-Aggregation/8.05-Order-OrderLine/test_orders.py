
import unittest
from orders import Order


class TestOrders(unittest.TestCase):
    def test_same_products_are_combined(self):
        order = Order()
        order.add("Хліб", 2)
        order.add("Хліб", 3)

        self.assertEqual(order.lines(), (("Хліб", 5),))

    def test_total(self):
        order = Order()
        order.add("Хліб", 2)
        order.add("Молоко", 1)

        self.assertEqual(order.total({"Хліб": 30, "Молоко": 40}), 100)

    def test_lines_are_read_only(self):
        order = Order()
        order.add("Хліб", 1)

        self.assertIsInstance(order.lines(), tuple)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            Order().add("Хліб", 0)


if __name__ == "__main__":
    unittest.main()
