import math

REAL = (int, float)


class Complex:
    """Complex number."""

    def __init__(self, real: float, imag: float = 0):
        if not isinstance(real, REAL) or not isinstance(imag, REAL):
            raise ValueError("Parts must be numbers.")

        self.real = real
        self.imag = imag

    def __add__(self, other):
        other = self._convert(other)

        if other is None:
            return NotImplemented

        return Complex(self.real + other.real, self.imag + other.imag)

    __radd__ = __add__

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

    __rmul__ = __mul__

    def __abs__(self):
        return math.hypot(self.real, self.imag)

    def __eq__(self, other):
        other = self._convert(other)

        if other is None:
            return NotImplemented

        return (self.real, self.imag) == (other.real, other.imag)

    def __str__(self):
        sign = "-" if self.imag < 0 else "+"

        return f"{self.real} {sign} {abs(self.imag)}i"

    def __repr__(self):
        return f"Complex({self.real}, {self.imag})"

    def conjugate(self) -> "Complex":
        return Complex(self.real, -self.imag)

    @staticmethod
    def _convert(value) -> "Complex | None":
        if isinstance(value, Complex):
            return value

        if isinstance(value, REAL):
            return Complex(value)

        return None
