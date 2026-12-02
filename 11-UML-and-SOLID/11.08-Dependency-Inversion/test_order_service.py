
import unittest
from order_service import OrderService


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


class TestOrderService(unittest.TestCase):

    def setUp(self):
        self.repository = InMemoryRepository()
        self.notifier = FakeNotifier()

        self.service = OrderService(
            self.repository,
            self.notifier
        )

    def test_order_saved(self):
        self.service.create_order("Order 1")

        self.assertEqual(
            self.repository.orders,
            ["Order 1"]
        )

    def test_notification_sent(self):
        self.service.create_order("Order 2")

        self.assertEqual(len(self.notifier.messages), 1)

    def test_notification_contains_order(self):
        self.service.create_order("Order 3")

        self.assertIn(
            "Order 3",
            self.notifier.messages[0]
        )

    def test_empty_order(self):
        self.service.create_order("")

        self.assertEqual(self.repository.orders, [""])
        self.assertEqual(len(self.notifier.messages), 1)


if __name__ == "__main__":
    unittest.main()
