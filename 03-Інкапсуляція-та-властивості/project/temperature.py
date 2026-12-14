class Temperature:
    """Temperature available in Celsius and Fahrenheit."""

    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius: float = 0):
        """Create temperature."""
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        """Degrees Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float):
        """Set degrees Celsius, not below absolute zero."""
        if value < self.ABSOLUTE_ZERO:
            raise ValueError("Temperature is below absolute zero.")

        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        """Degrees Fahrenheit."""
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float):
        """Set temperature using degrees Fahrenheit."""
        self.celsius = (value - 32) * 5 / 9
