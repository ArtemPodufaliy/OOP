from dataclasses import dataclass


@dataclass(frozen=True)
class PartInfo:
    """Data for a part that Computer creates (composition)."""

    name: str
    feature: str
    price: float
