from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Base payment method with a commission."""

    @abstractmethod
    def fee(self, amount: float) -> float:
        """Return commission for the amount."""

    def pay(self, amount: float) -> tuple[float, float]:
        """Return charged money and commission."""
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        fee = round(self.fee(amount), 2)

        return round(amount + fee, 2), fee
