
"""Клас для роботи з прямокутником."""


class Rectangle:
    """Зберігає розміри прямокутника."""

    def __init__(self, width, height):
        """Створює прямокутник."""
        self.width = width
        self.height = height

    @property
    def width(self):
        """Повертає ширину."""
        return self._width

    @width.setter
    def width(self, value):
        """Перевіряє та встановлює ширину."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Ширина повинна бути числом")

        if value <= 0:
            raise ValueError("Ширина повинна бути додатною")

        self._width = value

    @property
    def height(self):
        """Повертає висоту."""
        return self._height

    @height.setter
    def height(self, value):
        """Перевіряє та встановлює висоту."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Висота повинна бути числом")

        if value <= 0:
            raise ValueError("Висота повинна бути додатною")

        self._height = value

    @property
    def area(self):
        """Обчислює площу."""
        return self._width * self._height

    @property
    def perimeter(self):
        """Обчислює периметр."""
        return 2 * (self._width + self._height)


if __name__ == "__main__":
    rectangle1 = Rectangle(5, 10)
    rectangle2 = Rectangle(4, 6)
    rectangle3 = Rectangle(8, 3)

    print("Площа першого:", rectangle1.area)
    print("Периметр першого:", rectangle1.perimeter)
    print("Площа другого:", rectangle2.area)
    print("Площа третього:", rectangle3.area)

