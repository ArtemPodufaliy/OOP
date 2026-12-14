class Mover:
    """Movement component of an entity (composition)."""

    def __init__(self, speed: int):
        self.speed = speed
        self._position = 0

    @property
    def position(self) -> int:
        return self._position

    def move(self):
        self._position += self.speed
