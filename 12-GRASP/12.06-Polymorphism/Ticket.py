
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
    """Обчислює загальну вартість квитків."""
    if base < 0:
        raise ValueError("Ціна не може бути від'ємною")

    return sum(ticket.price(base) for ticket in tickets)


if __name__ == "__main__":
    base_price = 100

    adult = Adult()
    child = Child()
    senior = Senior()
    group = Group(5)

    tickets = [adult, child, senior, group]

    print("=== Розрахунок вартості квитків ===")
    print("Базова ціна квитка:", base_price, "грн")

    print("\nДорослий квиток:", adult.price(base_price), "грн")
    print("Дитячий квиток:", child.price(base_price), "грн")
    print("Пільговий квиток:", senior.price(base_price), "грн")
    print("Груповий квиток:", group.price(base_price), "грн")
    print("Розмір групи:", group.size, "осіб")

    result = total(tickets, base_price)

    print("\nЗагальна вартість:", result, "грн")

    print("\n=== Перевірка результатів ===")

    assert adult.price(100) == 100
    assert child.price(100) == 50
    assert senior.price(100) == 70
    assert group.price(100) == 90
    assert result == 310

    print("Усі перевірки пройдено успішно!")
