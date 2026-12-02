"""Тести транзакцій бази даних."""

import pytest

from ch09_exceptions.task_09_5 import Database, Transaction


def test_successful_transaction():
    """Перевіряє збереження змін."""
    db = Database({"name": "Artem"})

    with Transaction(db):
        db.data["age"] = 18

    assert db.data["age"] == 18


def test_rollback_transaction():
    """Перевіряє скасування змін після помилки."""
    db = Database({"balance": 100})

    with pytest.raises(ValueError):
        with Transaction(db):
            db.data["balance"] = 0
            raise ValueError("Помилка транзакції")

    assert db.data["balance"] == 100


def test_empty_database():
    """Перевіряє роботу з порожньою базою."""
    db = Database()

    with Transaction(db):
        db.data["item"] = "Book"

    assert db.data == {"item": "Book"}


def test_exception_is_not_hidden():
    """Перевіряє, що виняток передається далі."""
    db = Database({"value": 10})

    with pytest.raises(RuntimeError):
        with Transaction(db):
            db.data["value"] = 20
            raise RuntimeError("Помилка")

    assert db.data["value"] == 10
  
