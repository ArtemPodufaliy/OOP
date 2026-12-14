class Employee:
    """Employee with a base rate."""

    def __init__(self, name: str, rate: float):
        if rate < 0:
            raise ValueError("Rate can't be negative.")

        self.name = name
        self.rate = rate

    def pay(self) -> float:
        return self.rate
