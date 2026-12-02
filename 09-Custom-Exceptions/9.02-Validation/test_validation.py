"""Тести перевірки даних користувача."""

import pytest

from ch09_exceptions.task_09_2 import (
    validate_user,
    collect_errors,
    ValidationError
)


def test_valid_user():
    """Перевіряє правильні дані."""
    data = {
        "name": "Artem",
        "age": 18,
        "email": "test@gmail.com"
    }

    assert validate_user(data) is True


def test_empty_name():
    """Перевіряє порожнє ім'я."""
    data = {
        "name": "",
        "age": 18,
        "email": "test@gmail.com"
    }

    with pytest.raises(ValidationError) as error:
        validate_user(data)

    assert error.value.field == "name"


def test_invalid_age():
    """Перевіряє неправильний вік."""
    data = {
        "name": "Artem",
        "age": 200,
        "email": "test@gmail.com"
    }

    with pytest.raises(ValidationError) as error:
        validate_user(data)

    assert error.value.field == "age"


def test_collect_errors():
    """Перевіряє збір декількох помилок."""
    data = {
        "name": "",
        "age": 200,
        "email": "wrong"
    }

    errors = collect_errors(data)

    assert len(errors) == 3
