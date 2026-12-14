from project.task_12_10.booking import Booking
from project.task_12_10.booking_error import BookingError
from project.task_12_10.price_rules import PriceRule


class Session:
    """Information Expert and Creator: knows seats, makes bookings."""

    def __init__(self, seats: int, price: float):
        """Create a session with seats numbered from 1."""
        if seats <= 0 or price < 0:
            raise ValueError("Incorrect seats or price.")

        self._free_seats = set(range(1, seats + 1))
        self._seats = seats
        self._price = price

    def book(self, seat: int, rule: PriceRule) -> Booking:
        """Take a free seat."""
        if not 1 <= seat <= self._seats:
            raise BookingError("Seat doesn't exist.")

        if seat not in self._free_seats:
            raise BookingError("Seat is already taken.")

        self._free_seats.remove(seat)

        return Booking(seat, rule.apply(self._price))
