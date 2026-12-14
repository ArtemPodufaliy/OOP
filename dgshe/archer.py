from collections.abc import Callable

from project.task_6_10.character import Character


class Archer(Character):
    """Character that can miss."""

    def __init__(self, damage: int, dice: Callable[[], bool]):
        """Create an archer. The dice returns True on a hit."""
        super().__init__(damage)
        self.dice = dice

    def attack(self) -> int:
        """Return damage on a hit and zero on a miss."""
        return self.damage if self.dice() else 0
