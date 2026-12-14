from project.task_5_4.shape import Shape


class Rectangle(Shape):
    """Shape with a width and a height."""

    def __init__(self, width: float, height: float):
        if width <= 0 or height <= 0:
            raise ValueError("Sides must be positive.")

        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height
