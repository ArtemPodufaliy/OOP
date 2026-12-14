from abc import ABC, abstractmethod


class Shape(ABC):
    """Immutable shape."""

    @abstractmethod
    def area(self) -> float:
        pass
