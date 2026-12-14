from statistics import mean, median


class Stats:
    """High Cohesion: calculates statistics of numbers."""

    def average(self, numbers: list[float]) -> float:
        """Return the average value."""
        return mean(numbers)

    def median(self, numbers: list[float]) -> float:
        """Return the median value."""
        return median(numbers)
