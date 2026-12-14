class City:
    """Information Expert: knows its name."""

    def __init__(self, name: str):
        """Create a city."""
        self._name = name

    def city_name(self) -> str:
        """Return name of the city."""
        return self._name
