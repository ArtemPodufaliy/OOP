from abc import ABC, abstractmethod

from project.task_11_8.order import Order


class OrderRepository(ABC):
    """Storage of orders."""

    @abstractmethod
    def save(self, order: Order):
        pass


class Notifier(ABC):
    """Sends messages to customers."""

    @abstractmethod
    def notify(self, email: str, message: str):
        pass
