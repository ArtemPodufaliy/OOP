from project.task_6_4.payment_method import PaymentMethod


class Card(PaymentMethod):
    """Bank card with 1.5 % commission."""

    RATE = 0.015

    def fee(self, amount: float) -> float:
        """Return card commission."""
        return amount * self.RATE
