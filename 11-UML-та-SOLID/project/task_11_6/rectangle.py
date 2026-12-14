from dataclasses import dataclass, replace

from project.task_11_6.shape import Shape


@dataclass(frozen=True)
class Rectangle(Shape):
    """Rectangle that returns new objects on changes."""

    width: float
    height: float

    def with_width(self, width: float) -> "Rectangle":
        return replace(self, width=width)

    def with_height(self, height: float) -> "Rectangle":
        return replace(self, height=height)

    def area(self) -> float:
        return self.width * self.height
