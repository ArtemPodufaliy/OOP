from project.task_5_10.item import Item


class Armor(Item):
    """Item that has defense."""

    def __init__(self, name: str, weight: float, defense: int):
        super().__init__(name, weight)

        if defense < 0:
            raise ValueError("Defense can't be negative.")

        self.defense = defense
