
from abc import ABC, abstractmethod
from dataclasses import dataclass


class Shape(ABC):
    """Спільний клас геометричних фігур."""

    @abstractmethod
    def area(self):
        pass


@dataclass(frozen=True)
class Rectangle(Shape):
    width: float
    height: float

    def __post_init__(self):
        if self.width < 0 or self.height < 0:
            raise ValueError("Розміри не можуть бути від'ємними")

    def area(self):
        return self.width * self.height


@dataclass(frozen=True)
class Square(Shape):
    side: float

    def __post_init__(self):
        if self.side < 0:
            raise ValueError("Сторона не може бути від'ємною")

    def area(self):
        return self.side ** 2


def stretch(rect):
    # Створюємо новий прямокутник, не змінюючи старий.
    return Rectangle(5, 4)


if __name__ == "__main__":
    rectangle = Rectangle(2, 3)
    square = Square(4)

    print("Площа прямокутника:", rectangle.area())
    print("Площа квадрата:", square.area())

    new_rectangle = stretch(rectangle)
    print("Нова площа:", new_rectangle.area())

