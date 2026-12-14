class Account:
    """Account that can't have a negative balance."""

    def __init__(self, balance: float = 0):
        self.balance = balance

    def withdraw(self, amount: float):
        self._check_amount(amount)

        if amount > self.balance:
            raise ValueError("Not enough money.")

        self.balance -= amount

    def _check_amount(self, amount: float):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
