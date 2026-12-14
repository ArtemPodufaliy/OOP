from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Information Expert: knows its own name and price."""

    name: str
    price: float
