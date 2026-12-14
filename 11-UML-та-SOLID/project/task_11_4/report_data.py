class ReportData:
    """Calculates statistics of values."""

    def __init__(self, values: list[float]):
        self.values = list(values)

    def sum(self) -> float:
        return sum(self.values)

    def avg(self) -> float:
        if not self.values:
            return 0.0

        return self.sum() / len(self.values)
