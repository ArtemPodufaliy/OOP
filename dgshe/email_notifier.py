from project.task_6_2.notifier import Notifier


class EmailNotifier(Notifier):
    """Sends notifications by email."""

    def send(self, to: str, text: str) -> str:
        """Send an email."""
        return f"Email to {to}: {text}"
