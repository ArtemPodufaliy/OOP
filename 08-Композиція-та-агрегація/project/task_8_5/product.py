from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Product exists without orders (aggregation)."""

    name: str
    price: float
