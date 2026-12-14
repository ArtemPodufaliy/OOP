from project.task_12_9.rate_provider import RateProvider


class FixedRates(RateProvider):
    """Protected Variations: one of the sources of rates."""

    def __init__(self, rates: dict[tuple[str, str], float]):
        """Create a provider from a table of rates."""
        self._rates = dict(rates)

    def rate(self, source: str, target: str) -> float:
        """Return a rate from the table."""
        if source == target:
            return 1.0

        if (source, target) not in self._rates:
            raise ValueError(f"No rate from {source} to {target}.")

        return self._rates[(source, target)]
