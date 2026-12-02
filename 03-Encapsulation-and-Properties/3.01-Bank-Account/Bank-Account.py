
"""Клас для роботи з банківським рахунком."""


class BankAccount:
    """Зберігає дані банківського рахунку."""

    def __init__(self, owner, balance=0):
        """Створює рахунок."""
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Некоректне ім'я власника")

        if isinstance(balance, bool) or not isinstance(balance, (int, float)):
            raise ValueError("Баланс повинен бути числом")

        if balance < 0:
            raise ValueError("Баланс не може бути від'ємним")

        self._owner = owner.strip()
        self._balance = balance
        self._history = []

    @property
    def owner(self):
        """Повертає ім'я власника."""
        return self._owner

    @property
    def balance(self):
        """Повертає поточний баланс."""
        return self._balance

    def deposit(self, amount):
        """Поповнює рахунок."""
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise ValueError("Сума повинна бути числом")

        if amount <= 0:
            raise ValueError("Сума повинна бути додатною")

        self._balance += amount
        self._history.append(("Поповнення", amount))

    def withdraw(self, amount):
        """Знімає гроші з рахунку."""
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise ValueError("Сума повинна бути числом")

        if amount <= 0 or amount > self._balance:
            raise ValueError("Некоректна сума")

        self._balance -= amount
        self._history.append(("Зняття", amount))

    def history(self):
        """Повертає копію історії операцій."""
        return self._history.copy()


if __name__ == "__main__":
    account1 = BankAccount("Іван", 1000)
    account2 = BankAccount("Петро", 500)
    account3 = BankAccount("Олена", 2000)

    account1.deposit(300)
    account1.withdraw(100)

    print("Власник:", account1.owner)
    print("Баланс:", account1.balance)
    print("Історія:", account1.history())
    print("Баланс Петра:", account2.balance)
    print("Баланс Олени:", account3.balance)

