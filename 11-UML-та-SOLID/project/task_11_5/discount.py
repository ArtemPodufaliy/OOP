from abc import ABC, abstractmethod


class Discount(ABC):
    """Strategy of a discount."""

    @property
    @abstractmethod
    def rate(self) -> float:
        """Part of the price that is subtracted."""

    def apply(self, amount: float) -> float:
        if amount < 0:
            raise ValueError("Amount can't be negative.")

        return amount * (1 - self.rate)
