
"""Клас для роботи з многочленами."""


class Polynomial:
    """Коефіцієнти зберігаються починаючи з вільного члена."""

    def __init__(self, coefficients):
        if not isinstance(coefficients, (list, tuple)) or not coefficients:
            raise ValueError("Потрібно вказати коефіцієнти")

        for value in coefficients:
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                raise ValueError("Коефіцієнти повинні бути числами")

        self.coefficients = list(coefficients)

        # Прибираємо зайві нулі в кінці
        while len(self.coefficients) > 1 and self.coefficients[-1] == 0:
            self.coefficients.pop()

    @property
    def degree(self):
        return len(self.coefficients) - 1

    def __str__(self):
        parts = []

        for power, coefficient in enumerate(self.coefficients):
            if coefficient == 0:
                continue

            if power == 0:
                parts.append(str(coefficient))
            else:
                if coefficient == 1:
                    value = ""
                elif coefficient == -1:
                    value = "-"
                else:
                    value = str(coefficient)

                if power == 1:
                    parts.append(f"{value}x")
                else:
                    parts.append(f"{value}x^{power}")

        if not parts:
            return "0"

        return " + ".join(parts).replace("+ -", "- ")

    def __repr__(self):
        return f"Polynomial({self.coefficients!r})"

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented

        size = max(len(self.coefficients), len(other.coefficients))
        result = []

        for i in range(size):
            a = self.coefficients[i] if i < len(self.coefficients) else 0
            b = other.coefficients[i] if i < len(other.coefficients) else 0
            result.append(a + b)

        return Polynomial(result)

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented

        # Множимо кожен коефіцієнт на коефіцієнти другого многочлена
        result = [0] * (self.degree + other.degree + 1)

        for i, a in enumerate(self.coefficients):
            for j, b in enumerate(other.coefficients):
                result[i + j] += a * b

        return Polynomial(result)

    def __call__(self, x):
        """Обчислює значення многочлена для заданого x."""
        if not isinstance(x, (int, float)) or isinstance(x, bool):
            raise ValueError("x повинен бути числом")

        result = 0
        for coefficient in reversed(self.coefficients):
            result = result * x + coefficient

        return result


if __name__ == "__main__":
    a = Polynomial([1, 0, 2])
    b = Polynomial([2, 1])

    print("Перший многочлен:", a)
    print("Другий многочлен:", b)
    print("Сума:", a + b)
    print("Добуток:", a * b)
    print("Степінь:", a.degree)
    print("Значення при x = 2:", a(2))

