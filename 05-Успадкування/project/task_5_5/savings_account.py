from project.task_5_5.account import Account


class SavingsAccount(Account):
    """Account that earns interest."""

    def __init__(self, balance: float, rate: float):
        super().__init__(balance)
        self.rate = rate

    def add_interest(self):
        self.balance += self.balance * self.rate / 100
