"""Тести класу Interval."""

import pytest

from ch09_exceptions.task_09_8 import Interval, InvariantError


def test_create_interval():
    """Перевіряє створення інтервалу."""
    interval = Interval(2, 10)

    assert interval.lo == 2
    assert interval.hi == 10


def test_invalid_interval():
    """Перевіряє неправильні початкові межі."""
    with pytest.raises(InvariantError):
        Interval(10, 2)


def test_shift():
    """Перевіряє зміщення інтервалу."""
    interval = Interval(2, 5)
    interval.shift(3)

    assert interval.lo == 5
    assert interval.hi == 8


def test_widen():
    """Перевіряє розширення інтервалу."""
    interval = Interval(2, 5)
    interval.widen(2)

    assert interval.lo == 0
    assert interval.hi == 7


def test_set_lo_rollback():
    """Перевіряє, що межі не змінюються після помилки."""
    interval = Interval(2, 5)

    with pytest.raises(InvariantError):
        interval.set_lo(10)

    assert interval.lo == 2
    assert interval.hi == 5
