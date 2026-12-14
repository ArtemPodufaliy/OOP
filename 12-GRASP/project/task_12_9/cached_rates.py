from project.task_12_9.rate_provider import RateProvider


class CachedRates(RateProvider):
    """Protected Variations: adds a cache without changing clients."""

    def __init__(self, source_provider: RateProvider):
        """Wrap another provider."""
        self._provider = source_provider
        self._cache: dict[tuple[str, str], float] = {}
        self.source_calls = 0

    def rate(self, source: str, target: str) -> float:
        """Ask the source only if there is no cached rate."""
        key = (source, target)

        if key not in self._cache:
            self.source_calls += 1
            self._cache[key] = self._provider.rate(source, target)

        return self._cache[key]
