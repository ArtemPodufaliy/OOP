
from enum import Enum
from dataclasses import dataclass


class Status(Enum):
    """Можливі стани завдання."""
    NEW = "Нове"
    IN_PROGRESS = "В роботі"
    COMPLETED = "Виконано"


class Priority(Enum):
    """Рівні пріоритету."""
    LOW = "Низький"
    MEDIUM = "Середній"
    HIGH = "Високий"


@dataclass
class Task:
    """Клас для зберігання завдання."""
    title: str
    status: Status = Status.NEW
    priority: Priority = Priority.MEDIUM

    def start(self):
        # Переводимо завдання в роботу
        if self.status == Status.NEW:
            self.status = Status.IN_PROGRESS

    def complete(self):
        # Позначаємо завдання як виконане
        self.status = Status.COMPLETED

