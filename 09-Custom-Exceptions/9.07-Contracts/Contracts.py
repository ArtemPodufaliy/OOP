"""Декоратори для перевірки умов виконання функцій."""

from functools import wraps
from math import isqrt as math_isqrt


class ContractError(Exception):
    """Виняток при порушенні контракту."""


def requires(pred, msg):
    """Перевіряє умову перед виконанням функції."""

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not pred(*args, **kwargs):
                raise ContractError(msg)

            return fn(*args, **kwargs)

        return wrapper

    return decorator


def ensures(pred, msg):
    """Перевіряє результат після виконання функції."""

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            result = fn(*args, **kwargs)

            if not pred(result, *args, **kwargs):
                raise ContractError(msg)

            return result

        return wrapper

    return decorator


@requires(lambda n: isinstance(n, int) and not isinstance(n, bool) and n >= 0,
          "Число повинно бути невід'ємним цілим")
@ensures(lambda r, n: r * r <= n < (r + 1) ** 2,
         "Результат не відповідає умовам")
def isqrt(n):
    """Повертає цілу частину квадратного кореня."""
    return math_isqrt(n)


class Stack:
    """Стек для зберігання елементів."""

    def __init__(self):
        """Створює порожній стек."""
        self.items = []

    def push(self, item):
        """Додає елемент до стеку."""
        self.items.append(item)

    @requires(lambda self: len(self.items) > 0,
              "Не можна видалити елемент із порожнього стеку")
    def pop(self):
        """Видаляє та повертає останній елемент."""
        return self.items.pop()
