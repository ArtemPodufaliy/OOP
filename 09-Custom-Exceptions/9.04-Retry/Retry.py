"""Повторне виконання функцій у разі помилки."""


class RetryError(Exception):
    """Виняток після невдалих повторних спроб."""

    def __init__(self, errors):
        """Зберігає список усіх помилок."""
        self.errors = errors
        super().__init__("Усі спроби виконання завершилися помилкою")


def retry(fn, attempts, exceptions):
    """Повторює функцію до першого успішного виконання."""

    if attempts <= 0:
        raise ValueError("Кількість спроб повинна бути більшою за нуль")

    errors = []

    for _ in range(attempts):
        try:
            return fn()
        except exceptions as error:
            errors.append(error)

    raise RetryError(errors)
