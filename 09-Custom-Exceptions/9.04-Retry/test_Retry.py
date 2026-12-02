"""Тести повторного виконання функції."""

import pytest

from ch09_exceptions.task_09_4 import retry, RetryError


def test_successful_function():
    """Перевіряє успішне виконання."""
    def calculate():
        return 100

    assert retry(calculate, 3, (ValueError,)) == 100


def test_unstable_function():
    """Перевіряє функцію, яка спочатку видає помилки."""
    counter = {"value": 0}

    def unstable():
        counter["value"] += 1

        if counter["value"] < 3:
            raise ValueError("Тимчасова помилка")

        return "Успіх"

    result = retry(unstable, 5, (ValueError,))

    assert result == "Успіх"
    assert counter["value"] == 3


def test_all_attempts_failed():
    """Перевіряє вичерпання всіх спроб."""
    def failed():
        raise ValueError("Помилка")

    with pytest.raises(RetryError) as error:
        retry(failed, 3, (ValueError,))

    assert len(error.value.errors) == 3


def test_zero_attempts():
    """Перевіряє неправильну кількість спроб."""
    with pytest.raises(ValueError):
        retry(lambda: 10, 0, (ValueError,))
      
