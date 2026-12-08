class Temperature:
    """Temperature stored in degrees Celsius."""

    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius: float):
        """Create temperature that is not below absolute zero."""
        if not self.is_valid(celsius):
            raise ValueError("Temperature is below absolute zero.")

        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, fahrenheit: float) -> "Temperature":
        """Create temperature from degrees Fahrenheit."""
        return cls((fahrenheit - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, kelvin: float) -> "Temperature":
        """Create temperature from kelvins."""
        return cls(kelvin + cls.ABSOLUTE_ZERO)

    @staticmethod
    def is_valid(celsius: float) -> bool:
        """Check that temperature is physically possible."""
        return celsius >= Temperature.ABSOLUTE_ZERO

    def to_fahrenheit(self) -> float:
        """Return temperature in degrees Fahrenheit."""
        return self.celsius * 9 / 5 + 32
