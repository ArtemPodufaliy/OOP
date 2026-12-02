
import unittest

from task_10_10 import Inventory


class TestInventory(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory()

    def test_add_item(self):
        self.inventory["Хліб"] = 10

        self.assertEqual(self.inventory["Хліб"], 10)

    def test_update_item(self):
        self.inventory["Молоко"] = 5
        self.inventory["Молоко"] = 8

        self.assertEqual(self.inventory["Молоко"], 8)

    def test_delete_item(self):
        self.inventory["Хліб"] = 10
        del self.inventory["Хліб"]

        self.assertNotIn("Хліб", self.inventory)

    def test_length(self):
        self.inventory["Хліб"] = 10
        self.inventory["Молоко"] = 5

        self.assertEqual(len(self.inventory), 2)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            self.inventory["Цукор"] = -5


if __name__ == "__main__":
    unittest.main()
