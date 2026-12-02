"""Тести завантаження порту."""

import pytest

from ch09_exceptions.task_09_3 import load_port, ConfigError


def test_valid_port():
    """Перевіряє правильний порт."""
    assert load_port({"port": "8080"}) == 8080


def test_missing_port():
    """Перевіряє відсутність порту."""
    with pytest.raises(ConfigError) as error:
        load_port({})

    assert isinstance(error.value.__cause__, KeyError)


def test_invalid_port_value():
    """Перевіряє неправильне значення порту."""
    with pytest.raises(ConfigError) as error:
        load_port({"port": "abc"})

    assert isinstance(error.value.__cause__, ValueError)


def test_port_out_of_range():
    """Перевіряє порт за межами допустимого діапазону."""
    with pytest.raises(ConfigError):
        load_port({"port": 70000})
