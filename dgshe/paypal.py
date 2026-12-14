from project.task_6_4.payment_method import PaymentMethod


class PayPal(PaymentMethod):
    """PayPal with 3 % and 5 UAH commission."""

    RATE = 0.03
    FIXED_FEE = 5

    def fee(self, amount: float) -> float:
        """Return PayPal commission."""
        return amount * self.RATE + self.FIXED_FEE
