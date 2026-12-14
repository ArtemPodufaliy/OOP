from project.task_6_10.character import Character


class Mage(Character):
    """Character that spends mana to attack."""

    MANA_COST = 10
    WEAKNESS = 4

    def __init__(self, damage: int, mana: int):
        """Create a mage."""
        super().__init__(damage)
        self.mana = mana

    def attack(self) -> int:
        """Hit with full damage, or weakly without mana."""
        if self.mana < self.MANA_COST:
            return self.damage // self.WEAKNESS

        self.mana -= self.MANA_COST

        return self.damage
