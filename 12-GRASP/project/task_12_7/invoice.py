from dataclasses import dataclass


@dataclass(frozen=True)
class Invoice:
    """Information Expert: stores only data of an invoice."""

    number: int
    amount: float
