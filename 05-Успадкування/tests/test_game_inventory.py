from project.task_5_10.armor import Armor
from project.task_5_10.inventory import Inventory
from project.task_5_10.item import Item
from project.task_5_10.potion import Potion
from project.task_5_10.weapon import Weapon


def test_total_weight():
    inventory = Inventory()
    inventory.add(Potion("Potion", 1, 10))
    inventory.add(Armor("Shield", 5, 20))

    assert inventory.total_weight() == 6


def test_of_type():
    inventory = Inventory()
    potion = Potion("Potion", 1, 10)
    inventory.add(potion)
    inventory.add(Weapon("Sword", 3, 15))

    assert inventory.of_type(Potion) == [potion]
    assert isinstance(potion, Item)


def test_strongest_weapon():
    inventory = Inventory()
    assert inventory.strongest_weapon() is None

    axe = Weapon("Axe", 4, 25)
    inventory.add(Weapon("Sword", 3, 15))
    inventory.add(axe)

    assert inventory.strongest_weapon() is axe
