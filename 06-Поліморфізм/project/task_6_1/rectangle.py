from project.task_6_1.shape import Shape


class Rectangle(Shape):
    """Rectangle with two sides."""

    def __init__(self, width: float, height: float):
        """Create a rectangle."""
        if width <= 0 or height <= 0:
            raise ValueError("Sides must be positive.")

        self.width = width
        self.height = height

    def area(self) -> float:
        """Return area of the rectangle."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Return perimeter of the rectangle."""
        return 2 * (self.width + self.height)
