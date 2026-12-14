class Thermostat:
    """Keeps the target temperature inside the allowed range."""

    def __init__(self, min_t: float, max_t: float, target: float):
        """Create a thermostat."""
        if min_t > max_t:
            raise ValueError("Minimum can't be greater than maximum.")

        self._min_t = min_t
        self._max_t = max_t
        self.target = target

    @property
    def target(self) -> float:
        """Target temperature."""
        return self._target

    @target.setter
    def target(self, value: float):
        """Set target temperature, clamped to the range."""
        self._target = max(self._min_t, min(value, self._max_t))

    def heating_needed(self, current: float) -> bool:
        """Check whether it is colder than the target."""
        return current < self.target
