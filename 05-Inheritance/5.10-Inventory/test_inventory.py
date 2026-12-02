
"""Тести для предметів та інвентарю."""

import unittest

from inventory import Item, Weapon, Potion, Armor, Inventory


class TestInventory(unittest.TestCase):

    def test_add_item(self):
        inventory = Inventory()
        weapon = Weapon("Меч", 3, 50)

        inventory.add(weapon)

        self.assertEqual(len(inventory.items), 1)

    def test_total_weight(self):
        inventory = Inventory()

        inventory.add(Weapon("Меч", 3, 50))
        inventory.add(Potion("Зілля", 1, 30))
        inventory.add(Armor("Щит", 5, 20))

        self.assertEqual(inventory.total_weight(), 9)

    def test_of_type(self):
        inventory = Inventory()

        inventory.add(Weapon("Меч", 3, 50))
        inventory.add(Potion("Зілля", 1, 30))
        inventory.add(Weapon("Лук", 2, 40))

        weapons = inventory.of_type(Weapon)

        self.assertEqual(len(weapons), 2)
        self.assertTrue(all(isinstance(item, Weapon) for item in weapons))

    def test_strongest_weapon(self):
        inventory = Inventory()

        inventory.add(Weapon("Меч", 3, 50))
        inventory.add(Weapon("Сокира", 4, 70))

        self.assertEqual(inventory.strongest_weapon().name, "Сокира")

    def test_no_weapons(self):
        inventory = Inventory()
        inventory.add(Potion("Зілля", 1, 30))

        self.assertIsNone(inventory.strongest_weapon())

    def test_inheritance(self):
        weapon = Weapon("Меч", 3, 50)

        self.assertIsInstance(weapon, Weapon)
        self.assertIsInstance(weapon, Item)

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            Weapon("Меч", -3, 50)

    def test_invalid_item(self):
        inventory = Inventory()

        with self.assertRaises(ValueError):
            inventory.add("Меч")


if __name__ == "__main__":
    unittest.main()
