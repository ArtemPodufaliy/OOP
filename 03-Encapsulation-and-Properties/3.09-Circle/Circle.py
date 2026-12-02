
"""Клас для роботи з колом."""

import math


class Circle:
    """Зберігає радіус та площу кола."""

    def __init__(self, radius):
        """Створює коло."""
        self._area = None
        self._compute_count = 0
        self.radius = radius

    @property
    def radius(self):
        """Повертає радіус кола."""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Перевіряє та змінює радіус."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Радіус повинен бути числом")

        if value <= 0:
            raise ValueError("Радіус повинен бути додатним")

        self._radius = value

        # Після зміни радіуса потрібно перерахувати площу
        self._area = None

    @property
    def area(self):
        """Повертає площу кола."""
        if self._area is None:
            self._area = math.pi * self._radius ** 2
            self._compute_count += 1

        return self._area

    @property
    def compute_count(self):
        """Повертає кількість обчислень площі."""
        return self._compute_count


if __name__ == "__main__":
    circle1 = Circle(5)
    circle2 = Circle(3)
    circle3 = Circle(10)

    print("Площа першого кола:", circle1.area)
    print("Площа другого кола:", circle2.area)
    print("Площа третього кола:", circle3.area)

    # Повторне звернення не запускає обчислення
    print("Площа ще раз:", circle1.area)
    print("Кількість обчислень:", circle1.compute_count)

    circle1.radius = 7
    print("Нова площа:", circle1.area)
    print("Кількість обчислень:", circle1.compute_count)

