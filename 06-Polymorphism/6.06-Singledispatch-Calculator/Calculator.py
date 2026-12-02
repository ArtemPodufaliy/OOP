
"""Приклад ситуативного поліморфізму."""

from functools import singledispatch


@singledispatch
def describe(value):
    """Повертає опис об'єкта залежно від його типу."""
    return f"Невідомий тип: {value}"


@describe.register
def _(value: int):
    """Описує ціле число."""
    return f"Ціле число: {value}"


@describe.register
def _(value: float):
    """Описує дробове число."""
    return f"Дробове число: {value}"


@describe.register
def _(value: str):
    """Описує рядок."""
    return f"Рядок: {value}"


@describe.register
def _(value: list):
    """Описує список."""
    return f"Список із {len(value)} елементів"


@describe.register
def _(value: dict):
    """Описує словник."""
    return f"Словник із {len(value)} записів"


class Calculator:
    """Клас для додавання чисел або об'єднання рядків."""

    def add(self, *args):
        """Складає числа або з'єднує рядки."""
        if not args:
            return 0

        if all(isinstance(value, (int, float)) and not isinstance(value, bool)
               for value in args):
            return sum(args)

        if all(isinstance(value, str) for value in args):
            return "".join(args)

        raise TypeError("Не можна змішувати числа та рядки")


if __name__ == "__main__":
    values = [10, 2.5, "Привіт", [1, 2], {"a": 1}, None]

    for value in values:
        print(describe(value))

    calculator = Calculator()

    print("Сума:", calculator.add(2, 3, 4))
    print("Текст:", calculator.add("Добрий ", "день"))

