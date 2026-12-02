"""Завдання 12.10. Поєднання принципів GRASP."""


class Session:
    """Information Expert: сеанс знає вільні та зайняті місця."""

    def __init__(self, seats, price):
        self._available = set(seats)
        self.price = price

    def book_seat(self, seat):
        """Бронює місце, якщо воно вільне."""
        if seat not in self._available:
            raise ValueError("Місце зайняте або не існує")

        self._available.remove(seat)


class PriceRule:
    """Інтерфейс для правил ціноутворення."""

    def calculate(self, price):
        raise NotImplementedError


class StandardPrice(PriceRule):
    """Polymorphism: стандартне правило повертає повну ціну."""

    def calculate(self, price):
        return price


class VipPrice(PriceRule):
    """Polymorphism: VIP-квиток має надбавку 50 відсотків."""

    def calculate(self, price):
        return price * 1.5


class Booking:
    """Creator: бронювання створюється для конкретного сеансу."""

    def __init__(self, session, seat, price):
        self.session = session
        self.seat = seat
        self.price = price


class BookingRepository:
    """Pure Fabrication: окремо зберігає бронювання."""

    def __init__(self):
        self._bookings = []

    def save(self, booking):
        self._bookings.append(booking)

    def all(self):
        return tuple(self._bookings)


class BookingController:
    """Controller: приймає запит і координує бронювання."""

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


# Відповідальність -> клас -> принцип GRASP:
# Місця та їх стан -> Session -> Information Expert
# Розрахунок ціни -> PriceRule -> Polymorphism
# Створення бронювання -> Booking -> Creator
# Збереження бронювань -> BookingRepository -> Pure Fabrication
# Обробка запиту -> BookingController -> Controller


if __name__ == "__main__":
    session = Session(["A1", "A2"], 100)
    repository = BookingRepository()
    controller = BookingController(repository)

    result = controller.book(session, "A1", StandardPrice())

    assert result["ok"] is True
    assert result["price"] == 100
    assert len(repository.all()) == 1

    print("Завдання 12.10 виконано")
