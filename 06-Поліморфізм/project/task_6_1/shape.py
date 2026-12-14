from abc import ABC, abstractmethod


class Shape(ABC):
    """Base shape."""

    @abstractmethod
    def area(self) -> float:
        """Return area of the shape."""

    @abstractmethod
    def perimeter(self) -> float:
        """Return perimeter of the shape."""
