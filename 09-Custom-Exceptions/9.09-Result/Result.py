
"""Результат виконання операції: успіх або помилка."""


class ResultError(Exception):
    """Виняток при отриманні невдалого результату."""


class Result:
    """Зберігає результат або помилку."""

    def __init__(self, value=None, error=None):
        """Створює об'єкт результату."""
        self.value = value
        self.error = error

    @classmethod
    def ok(cls, value):
        """Створює успішний результат."""
        return cls(value=value)

    @classmethod
    def err(cls, error):
        """Створює результат із помилкою."""
        return cls(error=error)

    def is_ok(self):
        """Перевіряє, чи завершилась операція успішно."""
        return self.error is None

    def map(self, fn):
        """Застосовує функцію до успішного результату."""
        if self.is_ok():
            return Result.ok(fn(self.value))

        return self

    def unwrap(self):
        """Повертає значення або викликає збережену помилку."""
        if self.is_ok():
            return self.value

        if isinstance(self.error, BaseException):
            raise self.error

        raise ResultError(str(self.error))

    def unwrap_or(self, default):
        """Повертає значення або стандартне значення."""
        if self.is_ok():
            return self.value

        return default


def safe_div(a, b):
    """Виконує ділення та повертає Result."""
    if b == 0:
        return Result.err(ZeroDivisionError("Ділення на нуль"))

    return Result.ok(a / b)


def parse_int(s):
    """Перетворює текст на ціле число."""
    try:
        return Result.ok(int(s))
    except (ValueError, TypeError) as error:
        return Result.err(error)
