
"""Клас для роботи з комплексними числами."""


class Complex:
    """Зберігає дійсну та уявну частини числа."""

    def __init__(self, real, imag=0):
        for value in (real, imag):
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                raise ValueError("Частини числа повинні бути числами")

        self.real = real
        self.imag = imag

    def __str__(self):
        sign = "+" if self.imag >= 0 else "-"
        return f"{self.real} {sign} {abs(self.imag)}i"

    def __repr__(self):
        return f"Complex({self.real}, {self.imag})"

    def _convert(self, other):
        # Дійсне число можна перетворити на комплексне
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return Complex(other, 0)
        if isinstance(other, Complex):
            return other
        return None

    def __add__(self, other):
        other = self._convert(other)
        if other is None:
            return NotImplemented

        return Complex(self.real + other.real, self.imag + other.imag)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        other = self._convert(other)
        if other is None:
            return NotImplemented

        return Complex(self.real - other.real, self.imag - other.imag)

    def __rsub__(self, other):
        other = self._convert(other)
        if other is None:
            return NotImplemented
        return other - self

    def __mul__(self, other):
        other = self._convert(other)
        if other is None:
            return NotImplemented

        real = self.real * other.real - self.imag * other.imag
        imag = self.real * other.imag + self.imag * other.real

        return Complex(real, imag)

    def __abs__(self):
        return (self.real ** 2 + self.imag ** 2) ** 0.5

    def conjugate(self):
        """Повертає комплексно-спряжене число."""
        return Complex(self.real, -self.imag)

    def __eq__(self, other):
        if not isinstance(other, Complex):
            if not isinstance(other, (int, float)) or isinstance(other, bool):
                return NotImplemented
            other = Complex(other, 0)

        return self.real == other.real and self.imag == other.imag


if __name__ == "__main__":
    a = Complex(2, 3)
    b = Complex(1, -2)

    print("Перше число:", a)
    print("Друге число:", b)
    print("Сума:", a + b)
    print("Множення:", a * b)
    print("Спряжене число:", a.conjugate())
    print("Модуль:", abs(a))
    print("Додавання звичайного числа:", 2 + a)

