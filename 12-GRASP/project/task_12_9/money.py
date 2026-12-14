from dataclasses import dataclass

from project.task_12_9.rate_provider import RateProvider


@dataclass(frozen=True)
class Money:
    """Information Expert: has the amount, so converts itself."""

    amount: float
    currency: str

    def convert(self, to: str, provider: RateProvider) -> "Money":
        """Return money in another currency."""
        rate = provider.rate(self.currency, to)

        return Money(round(self.amount * rate, 2), to)
