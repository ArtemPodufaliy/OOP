from project.task_11_8.abstractions import Notifier, OrderRepository
from project.task_11_8.order import Order


class InMemoryRepository(OrderRepository):
    """Keeps orders in memory."""

    def __init__(self):
        self.orders: list[Order] = []

    def save(self, order: Order):
        self.orders.append(order)


class FakeNotifier(Notifier):
    """Remembers messages."""

    def __init__(self):
        self.messages: list[tuple[str, str]] = []

    def notify(self, email: str, message: str):
        self.messages.append((email, message))
