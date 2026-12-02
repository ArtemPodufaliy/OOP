
"""Репозиторій студентів."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Student:
    """Дані студента."""

    id: int
    name: str

    def __post_init__(self):
        if not isinstance(self.id, int) or isinstance(self.id, bool):
            raise TypeError("ID має бути цілим числом")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Ім'я не може бути порожнім")


class Repository(ABC):
    """Інтерфейс для збереження сутностей."""

    @abstractmethod
    def add(self, entity):
        pass

    @abstractmethod
    def get(self, id):
        pass

    @abstractmethod
    def all(self):
        pass

    @abstractmethod
    def remove(self, id):
        pass


class InMemoryRepository(Repository):
    """Реалізація репозиторію у пам'яті."""

    def __init__(self):
        self._items = {}

    def add(self, entity):
        if not isinstance(entity, Student):
            raise TypeError("Можна додавати лише Student")
        if entity.id in self._items:
            raise ValueError("Такий ID вже існує")
        self._items[entity.id] = entity

    def get(self, id):
        return self._items[id]

    def all(self):
        return list(self._items.values())

    def remove(self, id):
        del self._items[id]


if __name__ == "__main__":
    repo = InMemoryRepository()
    repo.add(Student(1, "Олена"))
    print(repo.all())

