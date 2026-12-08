import math


class Point:
    """Point on a 2D plane."""

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def distance_to(self, other: "Point") -> float:
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx: float, dy: float):
        self.x += dx
        self.y += dy

    def is_origin(self) -> bool:
        return self.x == 0 and self.y == 0
