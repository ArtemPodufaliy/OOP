# Responsibility       | Class             | GRASP principle
# ---------------------+-------------------+-------------------
# Know free seats      | Session           | Information Expert
# Create a booking     | Session           | Creator
# Calculate the price  | Standard, Vip     | Polymorphism
# Keep booking data    | Booking           | Information Expert
# Store bookings       | BookingRepository | Pure Fabrication
# Handle a request     | BookingController | Controller
from project.task_12_10.booking_error import BookingError
from project.task_12_10.booking_repository import BookingRepository
from project.task_12_10.price_rules import PriceRule
from project.task_12_10.session import Session


class BookingController:
    """Controller: handles requests and returns answers."""

    def __init__(self, session: Session, repository: BookingRepository):
        """Create a controller."""
        self._session = session
        self._repository = repository

    def book(self, seat: int, rule: PriceRule) -> dict:
        """Book a seat and describe the result."""
        try:
            booking = self._session.book(seat, rule)
        except BookingError as error:
            return {"ok": False, "error": error.message}

        self._repository.save(booking)

        return {"ok": True, "seat": booking.seat, "price": booking.price}
