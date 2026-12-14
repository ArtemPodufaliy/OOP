from abc import ABC, abstractmethod

from project.task_11_10.user import User


class UserRepository(ABC):
    """Storage of users."""

    @abstractmethod
    def save(self, user: User):
        pass


class Notifier(ABC):
    """Sends messages to users."""

    @abstractmethod
    def notify(self, user: User, message: str):
        pass
