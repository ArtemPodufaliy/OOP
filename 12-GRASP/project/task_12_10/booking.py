from dataclasses import dataclass


@dataclass(frozen=True)
class Booking:
    """Information Expert: stores the booked seat and its price."""

    seat: int
    price: float
