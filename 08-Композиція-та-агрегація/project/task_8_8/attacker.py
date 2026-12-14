class Attacker:
    """Attack component of an entity (composition)."""

    def __init__(self, damage: int):
        if damage < 0:
            raise ValueError("Damage can't be negative.")

        self.damage = damage
