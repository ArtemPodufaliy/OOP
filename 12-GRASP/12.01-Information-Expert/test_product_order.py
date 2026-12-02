"""Тести до завдання 12.1."""

import unittest
from product_order import Product, OrderLine, Order


class TestProductOrder(unittest.TestCase):

    def test_line_subtotal(self):
        product = Product("Хліб", 20)
        line = OrderLine(product, 3)
        self.assertEqual(line.subtotal(), 60)

    def test_order_total(self):
        product = Product("Молоко", 40)
        order = Order(10)
        order.add_line(OrderLine(product, 2))
        self.assertEqual(order.total(), 72)

    def test_zero_discount(self):
        product = Product("Книга", 100)
        order = Order()
        order.add_line(OrderLine(product, 1))
        self.assertEqual(order.total(), 100)


if __name__ == "__main__":
    unittest.main()
