
"""Класи геометричних фігур."""


class Shape:
    """Базовий клас геометричної фігури."""

    def area(self):
        raise NotImplementedError("Метод потрібно перевизначити")


class Rectangle(Shape):
    """Клас прямокутника."""

    def __init__(self, width, height):
        super().__init__()

        if width <= 0 or height <= 0:
            raise ValueError("Сторони повинні бути більшими за нуль")

        if (not isinstance(width, (int, float)) or isinstance(width, bool)
                or not isinstance(height, (int, float)) or isinstance(height, bool)):
            raise ValueError("Сторони повинні бути числами")

        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    """Клас квадрата, у якого всі сторони однакові."""

    def __init__(self, side):
        # Для квадрата ширина та висота однакові
        super().__init__(side, side)


if __name__ == "__main__":
    rectangle = Rectangle(5, 3)
    square = Square(4)

    print("Площа прямокутника:", rectangle.area())
    print("Площа квадрата:", square.area())

