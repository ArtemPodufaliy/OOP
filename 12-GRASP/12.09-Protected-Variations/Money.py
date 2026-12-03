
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
        """Отримує курс валюти."""
        if currency not in self._rates:
            raise ValueError("Невідома валюта")

        return self._rates[currency]


class CachedRates(RateProvider):
    """Зберігає отримані курси для повторного використання."""

    def __init__(self, source):
        self._source = source
        self._cache = {}
        self.requests = 0

    def get_rate(self, currency):
        """Повертає курс із кешу або джерела."""
        if currency not in self._cache:
            self._cache[currency] = self._source.get_rate(currency)
            self.requests += 1

        return self._cache[currency]


class Money:
    """Protected Variations: працює через інтерфейс курсів."""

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

    print("=== Конвертація валют ===")
    print("Початкова сума:", money.amount, money.currency)

    result1 = money.convert("USD", rates)
    print("\nЗвичайна конвертація:")
    print("400 UAH =", result1, "USD")

    result2 = money.convert("USD", cached)
    print("\nКонвертація через кеш:")
    print("400 UAH =", result2, "USD")

    result3 = money.convert("EUR", cached)
    print("\nКонвертація в євро:")
    print("400 UAH =", round(result3, 2), "EUR")

    result4 = money.convert("USD", cached)
    print("\nПовторна конвертація:")
    print("400 UAH =", result4, "USD")

    print("\n=== Інформація про кеш ===")
    print("Кількість звернень до джерела:", cached.requests)
    print("Кількість збережених курсів:", len(cached._cache))

    print("\n=== Перевірка результатів ===")

    assert result1 == 10
    assert result2 == 10
    assert result3 == round(400 / 43, 2)
    assert result4 == 10
    assert cached.requests == 3

    print("Усі перевірки пройдено успішно!")
