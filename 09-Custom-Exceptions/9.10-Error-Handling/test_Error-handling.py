"""Тести роботи репозиторію та сервісу."""

import pytest

from ch09_exceptions.task_09_10 import (
    Repository,
    UserService,
    NotFoundError,
    UserNotFoundError,
    BatchError,
    process_all
)


def test_repository_get():
    """Перевіряє отримання користувача."""
    repository = Repository({1: "Artem"})

    assert repository.get(1) == "Artem"


def test_repository_not_found():
    """Перевіряє відсутність користувача."""
    repository = Repository()

    with pytest.raises(NotFoundError):
        repository.get(10)


def test_service_error_chain():
    """Перевіряє перетворення винятку та його ланцюжок."""
    service = UserService(Repository())

    with pytest.raises(UserNotFoundError) as error:
        service.get_user(5)

    assert error.value.user_id == 5
    assert isinstance(error.value.__cause__, NotFoundError)


def test_process_all_success():
    """Перевіряє успішну пакетну обробку."""
    result = process_all([1, 2, 3], lambda x: x * 2)

    assert result == [2, 4, 6]


def test_process_all_errors():
    """Перевіряє збір помилок під час обробки."""
    def calculate(value):
        if value == 2:
            raise ValueError("Помилка числа")

        return value * 2

    with pytest.raises(BatchError) as error:
        process_all([1, 2, 3], calculate)

    assert len(error.value.errors) == 1
    assert isinstance(error.value.errors[0], ValueError)


def test_process_all_empty():
    """Перевіряє обробку порожнього списку."""
    assert process_all([], lambda x: x) == []
