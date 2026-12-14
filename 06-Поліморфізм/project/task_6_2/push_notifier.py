from project.task_6_2.notifier import Notifier


class PushNotifier(Notifier):
    """Sends push notifications."""

    def send(self, to: str, text: str) -> str:
        """Send a push notification."""
        return f"Push to {to}: {text}"
