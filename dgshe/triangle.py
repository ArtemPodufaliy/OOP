import math

from project.task_6_1.shape import Shape


class Triangle(Shape):
    """Triangle with three sides."""

    def __init__(self, a: float, b: float, c: float):
        """Create a triangle if such sides can form it."""
        if min(a, b, c) <= 0 or 2 * max(a, b, c) >= a + b + c:
            raise ValueError("Such triangle doesn't exist.")

        self.sides = (a, b, c)

    def area(self) -> float:
        """Return area using Heron's formula."""
        half = self.perimeter() / 2

        return math.sqrt(
            half * math.prod(half - side for side in self.sides))

    def perimeter(self) -> float:
        """Return sum of the sides."""
        return sum(self.sides)
