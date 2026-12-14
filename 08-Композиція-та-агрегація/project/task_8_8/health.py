class Health:
    """Health component of an entity (composition)."""

    def __init__(self, points: int):
        if points <= 0:
            raise ValueError("Health must be positive.")

        self._points = points

    @property
    def points(self) -> int:
        return self._points

    def take_damage(self, damage: int):
        self._points = max(self._points - damage, 0)
