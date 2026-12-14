from abc import ABC, abstractmethod


class Character(ABC):
    """Base game character."""

    def __init__(self, damage: int):
        """Create a character."""
        if damage < 0:
            raise ValueError("Damage can't be negative.")

        self.damage = damage

    @abstractmethod
    def attack(self) -> int:
        """Return damage dealt to an enemy."""
