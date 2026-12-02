
"""Логери та сервіс замовлень."""
from abc import ABC, abstractmethod


class Logger(ABC):
    """Інтерфейс журналювання."""

    @abstractmethod
    def log(self, level, msg):
        pass


class ListLogger(Logger):
    """Зберігає повідомлення у списку."""

    def __init__(self):
        self.messages = []

    def log(self, level, msg):
        self.messages.append((level, str(msg)))


class StreamLogger(Logger):
    """Записує повідомлення у переданий потік."""

    def __init__(self, stream):
        if not hasattr(stream, "write"):
            raise TypeError("Потрібен потік із методом write")
        self.stream = stream

    def log(self, level, msg):
        self.stream.write(f"[{level}] {msg}\n")


class NullLogger(Logger):
    """Ігнорує всі повідомлення."""

    def log(self, level, msg):
        pass


class OrderService:
    """Створює замовлення та записує результат у лог."""

    def __init__(self, logger):
        if not isinstance(logger, Logger):
            raise TypeError("Потрібен об'єкт Logger")
        self.logger = logger

    def place_order(self, order_id, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            self.logger.log("ERROR", f"Замовлення {order_id}: неправильна сума")
            raise ValueError("Сума замовлення має бути більшою за нуль")

        self.logger.log("INFO", f"Замовлення {order_id} оформлено на {amount}")
        return {"id": order_id, "amount": amount}


if __name__ == "__main__":
    logger = ListLogger()
    service = OrderService(logger)
    service.place_order(1, 250)
    print(logger.messages)

