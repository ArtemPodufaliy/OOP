
"""Абстрактні геометричні фігури."""
from abc import ABC, abstractmethod
from math import pi


class Shape(ABC):
    """Спільний інтерфейс для фігур."""

    @abstractmethod
    def area(self):
        """Повертає площу."""
        raise NotImplementedError

    @abstractmethod
    def perimeter(self):
        """Повертає периметр."""
        raise NotImplementedError

    def describe(self):
        """Короткий опис фігури."""
        return f"Площа: {self.area():.2f}, периметр: {self.perimeter():.2f}"


class Rect(Shape):
    """Прямокутник."""

    def __init__(self, width, height):
        if any(not isinstance(x, (int, float)) or isinstance(x, bool) or x <= 0
               for x in (width, height)):
            raise ValueError("Сторони мають бути додатними числами")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Circle(Shape):
    """Коло."""

    def __init__(self, radius):
        if not isinstance(radius, (int, float)) or isinstance(radius, bool) or radius <= 0:
            raise ValueError("Радіус має бути додатним числом")
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2

    def perimeter(self):
        return 2 * pi * self.radius


if __name__ == "__main__":
    for shape in (Rect(4, 3), Circle(2)):
        print(shape.describe())

