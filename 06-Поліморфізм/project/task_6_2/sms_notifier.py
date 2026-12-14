from project.task_6_2.notifier import Notifier


class SmsNotifier(Notifier):
    """Sends short text messages."""

    MAX_LENGTH = 20

    def send(self, to: str, text: str) -> str:
        """Send an SMS with the text cut to 20 characters."""
        return f"SMS to {to}: {text[:self.MAX_LENGTH]}"
