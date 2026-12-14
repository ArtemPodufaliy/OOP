class BankAccount:
    """Bank account with a history of operations."""

    def __init__(self, owner: str, balance: float = 0):
        """Create an account."""
        if balance < 0:
            raise ValueError("Balance can't be negative.")

        self._owner = owner
        self._balance = balance
        self._history: list[tuple[str, float]] = []

    @property
    def owner(self) -> str:
        """Owner of the account."""
        return self._owner

    @property
    def balance(self) -> float:
        """Current balance."""
        return self._balance

    def deposit(self, amount: float):
        """Put money to the account."""
        self._check_amount(amount)
        self._balance += amount
        self._history.append(("deposit", amount))

    def withdraw(self, amount: float):
        """Take money from the account."""
        self._check_amount(amount)

        if amount > self._balance:
            raise ValueError("Not enough money.")

        self._balance -= amount
        self._history.append(("withdraw", amount))

    def history(self) -> list[tuple[str, float]]:
        """Return a copy of the operations list."""
        return list(self._history)

    def _check_amount(self, amount: float):
        """Reject amounts that are not positive."""
        if amount <= 0:
            raise ValueError("Amount must be positive.")
