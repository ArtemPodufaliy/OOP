from abc import ABC, abstractmethod


class Media(ABC):
    """Base media file with a title and a duration in seconds."""

    def __init__(self, title: str, duration: int):
        """Create a media file."""
        if duration <= 0:
            raise ValueError("Duration must be positive.")

        self.title = title
        self._duration = duration

    def duration(self) -> int:
        """Return duration in seconds."""
        return self._duration

    @abstractmethod
    def play(self) -> str:
        """Play the media."""
