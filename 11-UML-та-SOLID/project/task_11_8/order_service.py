from project.task_11_8.abstractions import Notifier, OrderRepository
from project.task_11_8.order import Order


class OrderService:
    """Places orders using injected dependencies."""

    def __init__(self, repository: OrderRepository, notifier: Notifier):
        self._repository = repository
        self._notifier = notifier

    def place(self, order: Order):
        if order.total <= 0:
            raise ValueError("Total must be positive.")

        self._repository.save(order)
        self._notifier.notify(order.email, f"Order #{order.id} accepted.")
