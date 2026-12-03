
"""Завдання 12.10. Поєднання принципів GRASP."""


class Session:
    """Information Expert: відповідає за стан місць."""

    def __init__(self, seats, price):
        self._available = set(seats)
        self.price = price

    def book_seat(self, seat):
        """Бронює вільне місце."""
        if seat not in self._available:
            raise ValueError("Місце зайняте або не існує")

        self._available.remove(seat)

    def available_seats(self):
        """Повертає список вільних місць."""
        return sorted(self._available)


class PriceRule:
    """Базовий клас для розрахунку вартості."""

    def calculate(self, price):
        raise NotImplementedError


class StandardPrice(PriceRule):
    """Polymorphism: стандартна ціна квитка."""

    def calculate(self, price):
        return price


class VipPrice(PriceRule):
    """Polymorphism: VIP-квиток дорожчий на 50 відсотків."""

    def calculate(self, price):
        return price * 1.5


class Booking:
    """Creator: зберігає інформацію про бронювання."""

    def __init__(self, session, seat, price):
        self.session = session
        self.seat = seat
        self.price = price


class BookingRepository:
    """Pure Fabrication: зберігає всі бронювання."""

    def __init__(self):
        self._bookings = []

    def save(self, booking):
        self._bookings.append(booking)

    def all(self):
        return tuple(self._bookings)


class BookingController:
    """Controller: керує процесом бронювання."""

    def __init__(self, repository):
        self._repository = repository

    def book(self, session, seat, rule):
        """Створює бронювання та повертає результат."""
        try:
            price = rule.calculate(session.price)
            session.book_seat(seat)

            booking = Booking(session, seat, price)
            self._repository.save(booking)

            return {
                "ok": True,
                "seat": seat,
                "price": price
            }

        except ValueError as error:
            return {
                "ok": False,
                "error": str(error)
            }


# Information Expert -> Session
# Polymorphism -> PriceRule
# Creator -> Booking
# Pure Fabrication -> BookingRepository
# Controller -> BookingController


if __name__ == "__main__":
    session = Session(["A1", "A2", "A3", "A4"], 100)

    repository = BookingRepository()
    controller = BookingController(repository)

    print("=== Система бронювання квитків ===")
    print("Початкова ціна:", session.price, "грн")
    print("Вільні місця:", session.available_seats())

    print("\n=== Перше бронювання ===")

    result1 = controller.book(
        session, "A1", StandardPrice()
    )

    print("Місце:", result1["seat"])
    print("Результат:", "Успішно" if result1["ok"] else "Помилка")
    print("Вартість:", result1["price"], "грн")

    print("\n=== VIP-бронювання ===")

    result2 = controller.book(
        session, "A2", VipPrice()
    )

    print("Місце:", result2["seat"])
    print("Результат:", "Успішно" if result2["ok"] else "Помилка")
    print("Вартість:", result2["price"], "грн")

    print("\n=== Повторне бронювання ===")

    result3 = controller.book(
        session, "A1", StandardPrice()
    )

    print("Результат:", result3["error"])

    print("\n=== Вільні місця ===")
    print(session.available_seats())

    print("\n=== Усі бронювання ===")

    for booking in repository.all():
        print(
            f"Місце {booking.seat} - "
            f"{booking.price} грн"
        )

    print("\n=== Загальна сума ===")

    total = sum(
        booking.price for booking in repository.all()
    )

    print(total, "грн")

    print("\n=== Перевірка результатів ===")

    assert result1["ok"] is True
    assert result2["ok"] is True
    assert result3["ok"] is False
    assert result1["price"] == 100
    assert result2["price"] == 150
    assert len(repository.all()) == 2
    assert total == 250

    print("Усі перевірки пройдено успішно!")
