"""Тести класу Result."""

import pytest

from ch09_exceptions.task_09_9 import (
    Result,
    ResultError,
    safe_div,
    parse_int
)


def test_success_result():
    """Перевіряє успішний результат."""
    result = Result.ok(10)

    assert result.is_ok()
    assert result.unwrap() == 10


def test_error_result():
    """Перевіряє результат із помилкою."""
    result = Result.err(ValueError("Помилка"))

    assert not result.is_ok()

    with pytest.raises(ValueError):
        result.unwrap()


def test_map():
    """Перевіряє застосування функції."""
    result = Result.ok(5)
    new_result = result.map(lambda x: x * 2)

    assert new_result.unwrap() == 10


def test_safe_div():
    """Перевіряє ділення."""
    assert safe_div(10, 2).unwrap() == 5

    with pytest.raises(ZeroDivisionError):
        safe_div(10, 0).unwrap()


def test_parse_int():
    """Перевіряє перетворення тексту на число."""
    assert parse_int("123").unwrap() == 123

    result = parse_int("abc")

    assert not result.is_ok()
    assert result.unwrap_or(0) == 0
