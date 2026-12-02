
"""Клас для роботи з грошима."""


class Money:
    """Зберігає суму в копійках та назву валюти."""

    def __init__(self, amount, currency):
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise ValueError("Сума повинна бути цілим числом копійок")

        if not isinstance(currency, str) or not currency.strip():
            raise ValueError("Потрібно вказати валюту")

        self.amount = amount
        self.currency = currency.strip().upper()

    def __str__(self):
        return f"{self.amount} коп. ({self.currency})"

    def __repr__(self):
        return f"Money({self.amount}, {self.currency!r})"

    def _check_currency(self, other):
        if self.currency != other.currency:
            raise ValueError("Валюти повинні збігатися")

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)
        return Money(self.amount + other.amount, self.currency)

    def __radd__(self, other):
        # Потрібно для sum(), який починає додавання з нуля
        if other == 0:
            return Money(self.amount, self.currency)
        return NotImplemented

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)
        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, number):
        if not isinstance(number, (int, float)) or isinstance(number, bool):
            return NotImplemented

        return Money(round(self.amount * number), self.currency)

    def __rmul__(self, number):
        return self * number

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)
        return self.amount == other.amount

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)
        return self.amount < other.amount

    def __bool__(self):
        return self.amount != 0


if __name__ == "__main__":
    a = Money(1500, "UAH")
    b = Money(500, "UAH")

    print("Перша сума:", a)
    print("Друга сума:", b)
    print("Разом:", a + b)
    print("Після множення:", a * 2)
    print("Сума списку:", sum([a, b]))

