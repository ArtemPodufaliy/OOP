
"""Система надсилання повідомлень різними способами."""


class Notifier:
    """Базовий клас для надсилання повідомлень."""

    def send(self, to, text):
        """Формує повідомлення для отримувача."""
        raise NotImplementedError


class EmailNotifier(Notifier):
    """Надсилання повідомлень електронною поштою."""

    def send(self, to, text):
        return f"Email для {to}: {text}"


class SmsNotifier(Notifier):
    """Надсилання коротких текстових повідомлень."""

    def send(self, to, text):
        # Для SMS залишаємо не більше 20 символів
        short_text = text[:20]
        return f"SMS для {to}: {short_text}"


class PushNotifier(Notifier):
    """Надсилання push-сповіщень."""

    def send(self, to, text):
        return f"Push для {to}: {text}"


def broadcast(notifiers, to, text):
    """Надсилає повідомлення всіма переданими способами."""
    return [notifier.send(to, text) for notifier in notifiers]


if __name__ == "__main__":
    services = [
        EmailNotifier(),
        SmsNotifier(),
        PushNotifier()
    ]

    messages = broadcast(services, "user@example.com", "Привіт! Це тестове повідомлення.")

    for message in messages:
        print(message)

