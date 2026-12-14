from abc import ABC, abstractmethod


class Notifier(ABC):
    """Base notification sender."""

    @abstractmethod
    def send(self, to: str, text: str) -> str:
        """Send a message and return what was sent."""
