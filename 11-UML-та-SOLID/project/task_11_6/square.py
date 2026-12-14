from dataclasses import dataclass

from project.task_11_6.shape import Shape


@dataclass(frozen=True)
class Square(Shape):
    """Square is a shape, but not a rectangle subclass."""

    side: float

    def area(self) -> float:
        return self.side ** 2
