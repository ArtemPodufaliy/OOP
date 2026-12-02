
class Rectangle:
    """Клас для роботи з прямокутником."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    # Обчислення площі
    def area(self):
        return self.width * self.height

    # Обчислення периметра
    def perimeter(self):
        return 2 * (self.width + self.height)

    # Перевірка, чи є квадратом
    def is_square(self):
        return self.width == self.height


# Створення трьох прямокутників
r1 = Rectangle(5, 10)
r2 = Rectangle(4, 4)
r3 = Rectangle(3, 7)

print("Площа r1:", r1.area())
print("Периметр r1:", r1.perimeter())
print("Чи є r2 квадратом:", r2.is_square())
print("Площа r3:", r3.area())
