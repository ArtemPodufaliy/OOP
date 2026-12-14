from project.task_6_10.character import Character


class Warrior(Character):
    """Character with a constant damage."""

    def attack(self) -> int:
        """Hit with full damage."""
        return self.damage
