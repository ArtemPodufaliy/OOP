"""Тести до завдання 12.4."""

import unittest
from shipping import Address, City, Customer, Shipping


class TestShipping(unittest.TestCase):

    def test_city_name(self):
        customer = Customer(
            "Артем",
            Address("Центральна", City("Умань"))
        )
        self.assertEqual(customer.city_name(), "Умань")

    def test_shipping_cost(self):
        class TestCustomer:
            def city_name(self):
                return "Київ"

        self.assertEqual(Shipping().cost(TestCustomer()), 100)

    def test_other_city(self):
        class TestCustomer:
            def city_name(self):
                return "Львів"

        self.assertEqual(Shipping().cost(TestCustomer()), 150)


if __name__ == "__main__":
    unittest.main()
