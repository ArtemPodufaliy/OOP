
"""Сповіщення з впровадженням залежностей."""
from abc import ABC, abstractmethod


class Transport(ABC):
    """Інтерфейс способу доставки повідомлень."""

    @abstractmethod
    def send(self, recipient, message):
        pass


class SmtpTransport(Transport):
    """Демонстраційна реалізація SMTP."""

    def send(self, recipient, message):
        if not recipient or not message:
            raise ValueError("Адресат і повідомлення не можуть бути порожніми")

        return f"SMTP: повідомлення для {recipient} відправлено"


class FakeTransport(Transport):
    """Тестовий транспорт зберігає відправлені повідомлення."""

    def __init__(self):
        self.messages = []

    def send(self, recipient, message):
        self.messages.append((recipient, message))


class Notifier:
    """Notifier отримує транспорт ззовні (впровадження залежності)."""

    def __init__(self, transport):
        if not isinstance(transport, Transport):
            raise TypeError("Потрібен об'єкт Transport")

        self._transport = transport

    def notify(self, recipient, message):
        if not isinstance(recipient, str) or not recipient.strip():
            raise ValueError("Адресат не може бути порожнім")
        if not isinstance(message, str) or not message.strip():
            raise ValueError("Повідомлення не може бути порожнім")

        return self._transport.send(recipient, message)


if __name__ == "__main__":
    transport = FakeTransport()
    Notifier(transport).notify("user@example.com", "Привіт!")

    print(transport.messages)

