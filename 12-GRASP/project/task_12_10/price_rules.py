from abc import ABC, abstractmethod


class PriceRule(ABC):
    """Polymorphism: each rule calculates the price in its way."""

    @abstractmethod
    def apply(self, price: float) -> float:
        """Return the final price."""


class Standard(PriceRule):
    """Polymorphism: usual price."""

    def apply(self, price: float) -> float:
        """Keep the price."""
        return price


class Vip(PriceRule):
    """Polymorphism: price of a VIP seat."""

    MULTIPLIER = 1.5

    def apply(self, price: float) -> float:
        """Increase the price."""
        return price * self.MULTIPLIER
