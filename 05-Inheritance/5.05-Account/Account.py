
"""Класи банківських рахунків."""


class Account:
    """Базовий клас банківського рахунку."""

    def __init__(self, balance=0):
        if not isinstance(balance, (int, float)) or isinstance(balance, bool) or balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self.balance = balance

    def withdraw(self, amount):
        """Знімає гроші з рахунку."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Сума повинна бути більшою за нуль")

        if amount > self.balance:
            raise ValueError("Недостатньо коштів")

        self.balance -= amount
        return self.balance


class SavingsAccount(Account):
    """Ощадний рахунок із нарахуванням відсотків."""

    def __init__(self, balance=0, interest_rate=0):
        super().__init__(balance)

        if (not isinstance(interest_rate, (int, float))
                or isinstance(interest_rate, bool) or interest_rate < 0):
            raise ValueError("Відсоток не може бути від'ємним")

        self.interest_rate = interest_rate

    def add_interest(self):
        # Нараховуємо відсотки на поточний баланс
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        return self.balance


class CheckingAccount(Account):
    """Рахунок із можливістю використання овердрафту."""

    def __init__(self, balance=0, overdraft_limit=0):
        super().__init__(balance)

        if (not isinstance(overdraft_limit, (int, float))
                or isinstance(overdraft_limit, bool) or overdraft_limit < 0):
            raise ValueError("Ліміт не може бути від'ємним")

        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Сума повинна бути більшою за нуль")

        # Дозволяємо зняти гроші в межах овердрафту
        if amount > self.balance + self.overdraft_limit:
            raise ValueError("Перевищено ліміт овердрафту")

        return super().withdraw_with_overdraft(amount)

    def withdraw_with_overdraft(self, amount):
        self.balance -= amount
        return self.balance


if __name__ == "__main__":
    savings = SavingsAccount(1000, 5)
    checking = CheckingAccount(500, 300)

    print("Після нарахування відсотків:", savings.add_interest())
    print("Зняття з рахунку:", checking.withdraw(700))

