from project.task_5_10.item import Item


class Weapon(Item):
    """Item that has damage."""

    def __init__(self, name: str, weight: float, damage: int):
        super().__init__(name, weight)

        if damage < 0:
            raise ValueError("Damage can't be negative.")

        self.damage = damage
