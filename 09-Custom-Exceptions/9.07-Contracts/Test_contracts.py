"""Тести перевірки контрактів."""

import pytest

from ch09_exceptions.task_09_7 import (
    ContractError,
    isqrt,
    Stack
)


def test_isqrt():
    """Перевіряє обчислення квадратного кореня."""
    assert isqrt(25) == 5
    assert isqrt(10) == 3


def test_isqrt_negative():
    """Перевіряє заборону від'ємного числа."""
    with pytest.raises(ContractError):
        isqrt(-5)


def test_stack_pop():
    """Перевіряє видалення елемента зі стеку."""
    stack = Stack()
    stack.push(10)

    assert stack.pop() == 10


def test_empty_stack():
    """Перевіряє помилку для порожнього стеку."""
    stack = Stack()

    with pytest.raises(ContractError):
        stack.pop()
