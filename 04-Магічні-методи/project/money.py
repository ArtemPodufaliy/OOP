from functools import total_ordering


@total_ordering
class Money:
    """Amount of money in kopiykas with a currency."""

    def __init__(self, kopiykas: int, currency: str = "UAH"):
        if not isinstance(kopiykas, int) or not currency:
            raise ValueError("Incorrect amount or currency.")

        self.kopiykas = kopiykas
        self.currency = currency

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return Money(self.kopiykas + other.kopiykas, self.currency)

    def __radd__(self, other):
        # sum() starts adding from 0
        if other == 0:
            return Money(self.kopiykas, self.currency)

        return NotImplemented

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return Money(self.kopiykas - other.kopiykas, self.currency)

    def __mul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented

        return Money(round(self.kopiykas * number), self.currency)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return (self.kopiykas, self.currency) == (
            other.kopiykas, other.currency)

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return self.kopiykas < other.kopiykas

    def __hash__(self):
        return hash((self.kopiykas, self.currency))

    def __bool__(self):
        return self.kopiykas != 0

    def __str__(self):
        return f"{self.kopiykas / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.kopiykas}, '{self.currency}')"

    def _check_currency(self, other: "Money"):
        if self.currency != other.currency:
            raise ValueError("Currencies are different.")
