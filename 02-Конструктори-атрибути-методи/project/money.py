class Money:
    """Amount of money stored in kopiykas."""

    KOPIYKAS_IN_HRYVNIA = 100

    def __init__(self, kopiykas: int):
        """Create money from a number of kopiykas."""
        if kopiykas < 0:
            raise ValueError("Amount can't be negative.")

        self.kopiykas = kopiykas

    @classmethod
    def from_float(cls, amount: float) -> "Money":
        """Create money from hryvnias."""
        return cls(round(amount * cls.KOPIYKAS_IN_HRYVNIA))

    @classmethod
    def from_string(cls, text: str) -> "Money":
        """Create money from a string like '12.50'."""
        return cls.from_float(float(text))

    def to_float(self) -> float:
        """Return amount in hryvnias."""
        return self.kopiykas / self.KOPIYKAS_IN_HRYVNIA

    def __str__(self) -> str:
        """Return amount in format '12.50 грн'."""
        return f"{self.to_float():.2f} грн"
