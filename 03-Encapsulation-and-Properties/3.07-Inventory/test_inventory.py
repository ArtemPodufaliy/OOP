
"""Тести до задачі 3.7."""

import unittest

from inventory import Inventory


class TestInventory(unittest.TestCase):
    """Тести класу Inventory."""

    def test_add_item(self):
        inventory = Inventory()
        inventory.add("Телефон", 5)
        self.assertEqual(inventory.quantity("Телефон"), 5)

    def test_add_same_item(self):
        inventory = Inventory()
        inventory.add("Телефон", 5)
        inventory.add("Телефон", 3)
        self.assertEqual(inventory.quantity("Телефон"), 8)

    def test_remove_item(self):
        inventory = Inventory()
        inventory.add("Мишка", 10)
        inventory.remove("Мишка", 4)
        self.assertEqual(inventory.quantity("Мишка"), 6)

    def test_remove_all(self):
        inventory = Inventory()
        inventory.add("Мишка", 5)
        inventory.remove("Мишка", 5)
        self.assertEqual(inventory.quantity("Мишка"), 0)

    def test_remove_too_many(self):
        inventory = Inventory()
        inventory.add("Телефон", 2)

        with self.assertRaises(ValueError):
            inventory.remove("Телефон", 5)

    def test_invalid_quantity(self):
        inventory = Inventory()

        with self.assertRaises(ValueError):
            inventory.add("Телефон", -1)

    def test_items_copy(self):
        inventory = Inventory()
        inventory.add("Телефон", 5)

        result = inventory.items()
        result.clear()

        self.assertEqual(inventory.quantity("Телефон"), 5)


if __name__ == "__main__":
    unittest.main()
