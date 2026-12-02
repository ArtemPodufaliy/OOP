
from abc import ABC, abstractmethod


class OrderRepository(ABC):
    """Інтерфейс для роботи із замовленнями."""

    @abstractmethod
    def save(self, order):
        pass


class Notifier(ABC):
    """Інтерфейс для надсилання повідомлень."""

    @abstractmethod
    def send(self, message):
        pass


class OrderService:
    def __init__(self, repository, notifier):
        self.repository = repository
        self.notifier = notifier

    def create_order(self, order):
        # Зберігаємо замовлення.
        self.repository.save(order)

        # Надсилаємо повідомлення.
        self.notifier.send("Створено замовлення: " + str(order))

        return True


# Демонстраційні підставні класи.
class InMemoryRepository:
    def __init__(self):
        self.orders = []

    def save(self, order):
        self.orders.append(order)


class FakeNotifier:
    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)


if __name__ == "__main__":
    repository = InMemoryRepository()
    notifier = FakeNotifier()

    service = OrderService(repository, notifier)
    service.create_order("Замовлення №1")

    print("Збережені замовлення:", repository.orders)
    print("Повідомлення:", notifier.messages)

