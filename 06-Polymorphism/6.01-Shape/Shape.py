
"""Робота з різними геометричними фігурами."""

import math


class Shape:
    """Базовий клас геометричної фігури."""

    def area(self):
        """Повертає площу фігури."""
        raise NotImplementedError

    def perimeter(self):
        """Повертає периметр фігури."""
        raise NotImplementedError


class Circle(Shape):
    """Коло із заданим радіусом."""

    def __init__(self, radius):
        if not isinstance(radius, (int, float)) or isinstance(radius, bool) or radius <= 0:
            raise ValueError("Радіус повинен бути більшим за нуль")

        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """Прямокутник із шириною та висотою."""

    def __init__(self, width, height):
        if any(not isinstance(v, (int, float)) or isinstance(v, bool)
               or v <= 0 for v in (width, height)):
            raise ValueError("Сторони повинні бути додатними числами")

        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Triangle(Shape):
    """Трикутник із трьома сторонами."""

    def __init__(self, a, b, c):
        sides = (a, b, c)

        if any(not isinstance(v, (int, float)) or isinstance(v, bool)
               or v <= 0 for v in sides):
            raise ValueError("Сторони повинні бути додатними числами")

        # Перевіряємо, чи можна побудувати трикутник
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Такого трикутника не існує")

        self.a = a
        self.b = b
        self.c = c

    def perimeter(self):
        return self.a + self.b + self.c

    def area(self):
        # Формула Герона
        p = self.perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))


def total_area(shapes):
    """Обчислює сумарну площу всіх фігур."""
    return sum(shape.area() for shape in shapes)


def largest(shapes):
    """Повертає фігуру з найбільшою площею."""
    if not shapes:
        return None

    return max(shapes, key=lambda shape: shape.area())


def sort_by_area(shapes):
    """Повертає новий список фігур, відсортований за площею."""
    return sorted(shapes, key=lambda shape: shape.area())


if __name__ == "__main__":
    figures = [
        Circle(3),
        Rectangle(4, 5),
        Triangle(3, 4, 5)
    ]

    print("Загальна площа:", total_area(figures))
    print("Найбільша фігура:", type(largest(figures)).__name__)
    print("Сортування за площею:")

    for figure in sort_by_area(figures):
        print(type(figure).__name__, round(figure.area(), 2))

