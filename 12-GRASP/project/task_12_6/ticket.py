from abc import ABC, abstractmethod


class Ticket(ABC):
    """Polymorphism: every ticket type calculates its own price."""

    @abstractmethod
    def price(self, base: float) -> float:
        """Return price of the ticket."""
