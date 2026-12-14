from abc import ABC, abstractmethod
from pathlib import Path


class Saver(ABC):
    """Saves text of a report."""

    @abstractmethod
    def save(self, text: str):
        pass


class FileSaver(Saver):
    """Saves text to a file."""

    def __init__(self, path: str):
        self.path = Path(path)

    def save(self, text: str):
        self.path.write_text(text, encoding="utf-8")


class MemorySaver(Saver):
    """Keeps saved texts in memory."""

    def __init__(self):
        self.saved: list[str] = []

    def save(self, text: str):
        self.saved.append(text)
