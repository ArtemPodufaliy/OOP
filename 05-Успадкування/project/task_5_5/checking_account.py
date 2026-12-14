from project.task_5_5.account import Account


class CheckingAccount(Account):
    """Account with an overdraft limit."""

    def __init__(self, balance: float, overdraft: float):
        super().__init__(balance)
        self.overdraft = overdraft

    def withdraw(self, amount: float):
        self._check_amount(amount)

        if amount > self.balance + self.overdraft:
            raise ValueError("Overdraft limit exceeded.")

        self.balance -= amount
