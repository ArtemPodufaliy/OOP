from abc import ABC, abstractmethod


class RateProvider(ABC):
    """Protected Variations: hides where rates come from."""

    @abstractmethod
    def rate(self, source: str, target: str) -> float:
        """Return exchange rate."""
