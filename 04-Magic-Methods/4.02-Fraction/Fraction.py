
"""Клас для роботи зі звичайними дробами."""

from math import gcd
from functools import total_ordering


@total_ordering
class Fraction:
    """Зберігає чисельник і знаменник дробу."""

    def __init__(self, numerator, denominator):
        if not isinstance(numerator, int) or isinstance(numerator, bool):
            raise ValueError("Чисельник повинен бути цілим числом")

        if not isinstance(denominator, int) or isinstance(denominator, bool):
            raise ValueError("Знаменник повинен бути цілим числом")

        if denominator == 0:
            raise ValueError("Знаменник не може бути нулем")

        # Скорочуємо дріб
        common = gcd(numerator, denominator)
        numerator //= common
        denominator //= common

        # Знак залишаємо тільки в чисельнику
        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        self.numerator = numerator
        self.denominator = denominator

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        n = self.numerator * other.denominator + other.numerator * self.denominator
        d = self.denominator * other.denominator
        return Fraction(n, d)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        n = self.numerator * other.denominator - other.numerator * self.denominator
        d = self.denominator * other.denominator
        return Fraction(n, d)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return Fraction(
            self.numerator * other.numerator,
            self.denominator * other.denominator
        )

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        if other.numerator == 0:
            raise ValueError("Ділити на нуль не можна")

        return Fraction(
            self.numerator * other.denominator,
            self.denominator * other.numerator
        )

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (
            self.numerator == other.numerator
            and self.denominator == other.denominator
        )

    def __lt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (
            self.numerator * other.denominator
            < other.numerator * self.denominator
        )

    def __float__(self):
        return self.numerator / self.denominator


if __name__ == "__main__":
    a = Fraction(1, 2)
    b = Fraction(2, 4)

    print("Перший дріб:", a)
    print("Другий дріб:", b)
    print("Сума:", a + b)
    print("Добуток:", a * b)
    print("У вигляді числа:", float(a))

