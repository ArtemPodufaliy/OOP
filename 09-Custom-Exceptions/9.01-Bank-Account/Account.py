"""Банківський рахунок та власні винятки."""


class BankError(Exception):
    """Базовий виняток для банківських помилок."""


class InsufficientFundsError(BankError):
    """Помилка недостатньої кількості коштів."""

    def __init__(self, balance, needed):
        """Зберігає баланс та необхідну суму."""
        self.balance = balance
        self.needed = needed
        super().__init__("Недостатньо коштів на рахунку")


class AccountClosedError(BankError):
    """Помилка звернення до закритого рахунку."""


class Account:
    """Клас банківського рахунку."""

    def __init__(self, balance=0):
        """Створює рахунок із початковим балансом."""
        self.balance = balance
        self.closed = False

    def deposit(self, amount):
        """Поповнює рахунок."""
        if self.closed:
            raise AccountClosedError("Рахунок закритий")

        if amount <= 0:
            raise ValueError("Сума повинна бути більшою за нуль")

        self.balance += amount

    def withdraw(self, amount):
        """Знімає гроші з рахунку."""
        if self.closed:
            raise AccountClosedError("Рахунок закритий")

        if amount <= 0:
            raise ValueError("Сума повинна бути більшою за нуль")

        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)

        self.balance -= amount

    def close(self):
        """Закриває банківський рахунок."""
        if self.closed:
            raise AccountClosedError("Рахунок вже закритий")


      self.closed = True
