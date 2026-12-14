import math

from project.task_6_1.shape import Shape


class Circle(Shape):
    """Circle with a radius."""

    def __init__(self, radius: float):
        """Create a circle."""
        if radius <= 0:
            raise ValueError("Radius must be positive.")

        self.radius = radius

    def area(self) -> float:
        """Return area of the circle."""
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        """Return length of the circle."""
        return 2 * math.pi * self.radius
