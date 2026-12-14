from project.task_5_10.item import Item
from project.task_5_10.weapon import Weapon


class Inventory:
    """Collection of game items."""

    def __init__(self):
        self._items: list[Item] = []

    def add(self, item: Item):
        self._items.append(item)

    def total_weight(self) -> float:
        return sum(item.weight for item in self._items)

    def of_type(self, cls: type) -> list[Item]:
        return [item for item in self._items if isinstance(item, cls)]

    def strongest_weapon(self) -> Weapon | None:
        return max(self.of_type(Weapon),
                   key=lambda weapon: weapon.damage, default=None)
