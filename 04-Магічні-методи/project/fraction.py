import math
from functools import total_ordering


@total_ordering
class Fraction:
    """Fraction that is always reduced."""

    def __init__(self, numerator: int, denominator: int = 1):
        if denominator == 0:
            raise ValueError("Denominator can't be zero.")

        if denominator < 0:
            numerator, denominator = -numerator, -denominator

        divisor = math.gcd(numerator, denominator)
        self.numerator = numerator // divisor
        self.denominator = denominator // divisor

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        top = (self.numerator * other.denominator
               + other.numerator * self.denominator)

        return Fraction(top, self.denominator * other.denominator)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return self + Fraction(-other.numerator, other.denominator)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return Fraction(self.numerator * other.numerator,
                        self.denominator * other.denominator)

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        if other.numerator == 0:
            raise ZeroDivisionError("Can't divide by zero fraction.")

        return self * Fraction(other.denominator, other.numerator)

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (self.numerator, self.denominator) == (
            other.numerator, other.denominator)

    def __lt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (self.numerator * other.denominator
                < other.numerator * self.denominator)

    def __hash__(self):
        return hash((self.numerator, self.denominator))

    def __float__(self):
        return self.numerator / self.denominator

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"
