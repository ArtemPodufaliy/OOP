import math

NUMBER = (int, float)


class Vector:
    """2D vector."""

    def __init__(self, x: float, y: float):
        if not isinstance(x, NUMBER) or not isinstance(y, NUMBER):
            raise ValueError("Coordinates must be numbers.")

        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return self + (-other)

    def __mul__(self, number):
        if not isinstance(number, NUMBER):
            return NotImplemented

        return Vector(self.x * number, self.y * number)

    __rmul__ = __mul__

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return (self.x, self.y) == (other.x, other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def dot(self, other: "Vector") -> float:
        return self.x * other.x + self.y * other.y
