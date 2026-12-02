

"""Клас для роботи з двовимірними векторами."""


class Vector:
    """Зберігає координати вектора x та y."""

    def __init__(self, x, y):
        # Координати повинні бути числами
        if (not isinstance(x, (int, float)) or isinstance(x, bool)
                or not isinstance(y, (int, float)) or isinstance(y, bool)):
            raise ValueError("Координати повинні бути числами")

        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, number):
        if not isinstance(number, (int, float)) or isinstance(number, bool):
            return NotImplemented
        return Vector(self.x * number, self.y * number)

    def __rmul__(self, number):
        return self * number

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def dot(self, other):
        """Обчислює скалярний добуток двох векторів."""
        if not isinstance(other, Vector):
            raise TypeError("Потрібно передати Vector")
        return self.x * other.x + self.y * other.y


if __name__ == "__main__":
    a = Vector(2, 3)
    b = Vector(4, 1)

    print("Перший вектор:", a)
    print("Другий вектор:", b)
    print("Сума:", a + b)
    print("Множення:", a * 2)
    print("Довжина:", abs(a))
    print("Скалярний добуток:", a.dot(b))
