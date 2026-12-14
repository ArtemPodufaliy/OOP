from project.task_6_2.notifier import Notifier


def broadcast(notifiers: list[Notifier], to: str, text: str) -> list[str]:
    """Send the text with every notifier."""
    return [notifier.send(to, text) for notifier in notifiers]
