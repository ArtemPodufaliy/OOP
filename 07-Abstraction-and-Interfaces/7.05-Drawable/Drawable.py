
"""Структурний протокол для об'єктів, які можна малювати."""
from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    """Об'єкт із методом draw."""

    def draw(self) -> str:
        ...


class Circle:
    """Коло, яке вміє малюватися без наслідування протоколу."""

    def __init__(self, radius):
        if not isinstance(radius, (int, float)) or isinstance(radius, bool) or radius <= 0:
            raise ValueError("Радіус має бути додатним")
        self.radius = radius

    def draw(self):
        return f"Коло радіуса {self.radius}"


class Label:
    """Текстова мітка."""

    def __init__(self, text):
        if not isinstance(text, str):
            raise TypeError("Текст має бути рядком")
        self.text = text

    def draw(self):
        return f"Напис: {self.text}"


class NotDrawable:
    """Звичайний об'єкт без draw."""
    pass


def render_all(items):
    """Малює лише об'єкти з методом draw."""
    result = []
    for item in items:
        if isinstance(item, Drawable):
            result.append(item.draw())
    return result


if __name__ == "__main__":
    print(render_all([Circle(2), Label("Привіт"), NotDrawable()]))

