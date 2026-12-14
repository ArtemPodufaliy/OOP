from project.task_12_10.booking import Booking


class BookingRepository:
    """Pure Fabrication: stores bookings."""

    def __init__(self):
        """Create an empty repository."""
        self._bookings: list[Booking] = []

    def save(self, booking: Booking):
        """Save a booking."""
        self._bookings.append(booking)

    def all(self) -> tuple[Booking, ...]:
        """Return all bookings."""
        return tuple(self._bookings)
