from project.task_5_10.item import Item


class Potion(Item):
    """Item that has healing."""

    def __init__(self, name: str, weight: float, healing: int):
        super().__init__(name, weight)

        if healing < 0:
            raise ValueError("Healing can't be negative.")

        self.healing = healing
