
"""Розрахунок вартості платежів із різними комісіями."""


class Card:
    """Оплата карткою з комісією 1,5 відсотка."""

    def pay(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount < 0:
            raise ValueError("Сума повинна бути невід'ємною")

        fee = amount * 0.015
        return amount + fee, fee


class PayPal:
    """Оплата через PayPal з комісією 3 відсотки та 5 гривень."""

    def pay(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount < 0:
            raise ValueError("Сума повинна бути невід'ємною")

        fee = amount * 0.03 + 5
        return amount + fee, fee


class Crypto:
    """Оплата криптовалютою з комісією 0,5 відсотка."""

    def pay(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount < 0:
            raise ValueError("Сума повинна бути невід'ємною")

        fee = amount * 0.005
        return amount + fee, fee


def cheapest(methods, amount):
    """Повертає метод із найменшою комісією."""
    if not methods:
        return None

    return min(methods, key=lambda method: method.pay(amount)[1])


if __name__ == "__main__":
    methods = [Card(), PayPal(), Crypto()]

    for method in methods:
        charged, fee = method.pay(1000)
        print(type(method).__name__, "списано:", charged, "комісія:", fee)

    print("Найдешевший метод:", type(cheapest(methods, 1000)).__name__)

