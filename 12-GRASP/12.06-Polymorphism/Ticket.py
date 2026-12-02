"""Завдання 12.6. Принцип Polymorphism."""


class Adult:
    """Дорослий квиток має повну вартість."""

    def price(self, base):
        return base


class Child:
    """Дитячий квиток коштує половину."""

    def price(self, base):
        return base * 0.5


class Senior:
    """Пільговий квиток коштує 70 відсотків."""

    def price(self, base):
        return base * 0.7


class Group:
    """Груповий квиток має знижку 10 відсотків."""

    def __init__(self, size):
        if size <= 0:
            raise ValueError("Розмір групи має бути додатним")
        self.size = size

    def price(self, base):
        return base * 0.9


def total(tickets, base):
    """Обчислює суму квитків без перевірки їхніх типів."""
    if base < 0:
        raise ValueError("Ціна не може бути від'ємною")

    return sum(ticket.price(base) for ticket in tickets)


if __name__ == "__main__":
    tickets = [Adult(), Child(), Senior(), Group(5)]

    assert Adult().price(100) == 100
    assert Child().price(100) == 50
    assert total(tickets, 100) == 310

    print("Завдання 12.6 виконано")
