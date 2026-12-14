from project.task_6_4.payment_method import PaymentMethod


class Crypto(PaymentMethod):
    """Cryptocurrency with 0.5 % commission."""

    RATE = 0.005

    def fee(self, amount: float) -> float:
        """Return crypto commission."""
        return amount * self.RATE
