"""Завдання 12.9. Принцип Protected Variations."""


class RateProvider:
    """Інтерфейс для отримання курсів валют."""

    def get_rate(self, currency):
        """Повертає курс валюти."""
        raise NotImplementedError


class FixedRates(RateProvider):
    """Зберігає фіксовані курси валют."""

    def __init__(self, rates):
        self._rates = rates

    def get_rate(self, currency):
        if currency not in self._rates:
            raise ValueError("Невідома валюта")
        return self._rates[currency]


class CachedRates(RateProvider):
    """Зберігає отримані курси та рахує звернення до джерела."""

    def __init__(self, source):
        self._source = source
        self._cache = {}
        self.requests = 0

    def get_rate(self, currency):
        if currency not in self._cache:
            self._cache[currency] = self._source.get_rate(currency)
            self.requests += 1

        return self._cache[currency]


class Money:
    """Protected Variations: конвертація залежить від інтерфейсу курсів."""

    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def convert(self, to, provider):
        """Перераховує суму в іншу валюту."""
        source_rate = provider.get_rate(self.currency)
        target_rate = provider.get_rate(to)

        return self.amount * source_rate / target_rate


if __name__ == "__main__":
    rates = FixedRates({
        "UAH": 1,
        "USD": 40,
        "EUR": 43
    })

    cached = CachedRates(rates)
    money = Money(400, "UAH")

    assert money.convert("USD", rates) == 10
    assert money.convert("USD", cached) == 10
    assert money.convert("USD", cached) == 10
    assert cached.requests == 2

    print("Завдання 12.9 виконано")
