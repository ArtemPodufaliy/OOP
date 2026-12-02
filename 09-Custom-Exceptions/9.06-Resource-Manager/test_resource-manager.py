"""Тести менеджерів ресурсів."""

import pytest

from ch09_exceptions.task_09_6 import Resource, opened


def test_resource_open_and_close():
    """Перевіряє відкриття та закриття ресурсу."""
    log = []

    with Resource("File", log):
        assert log == ["Відкрито File"]

    assert log == ["Відкрито File", "Закрито File"]


def test_nested_resources():
    """Перевіряє порядок закриття вкладених ресурсів."""
    log = []

    with Resource("First", log):
        with Resource("Second", log):
            pass

    assert log == [
        "Відкрито First",
        "Відкрито Second",
        "Закрито Second",
        "Закрито First"
    ]


def test_opened_function():
    """Перевіряє роботу менеджера opened."""
    log = []

    with opened("Document", log) as name:
        assert name == "Document"

    assert log == ["Відкрито Document", "Закрито Document"]


def test_close_after_exception():
    """Перевіряє закриття ресурсу після помилки."""
    log = []

    with pytest.raises(ValueError):
        with opened("File", log):
            raise ValueError("Помилка")

    assert log == ["Відкрито File", "Закрито File"]
