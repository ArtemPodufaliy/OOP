from abc import ABC, abstractmethod


class TextFormatter(ABC):
    """Base text formatter."""

    @abstractmethod
    def format(self, s: str) -> str:
        """Return formatted string."""
