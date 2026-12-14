from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    """Order of a customer."""

    id: int
    email: str
    total: float
