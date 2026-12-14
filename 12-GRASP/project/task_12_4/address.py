from project.task_12_4.city import City


class Address:
    """Low Coupling: hides City behind city_name()."""

    def __init__(self, city: City):
        """Create an address."""
        self._city = city

    def city_name(self) -> str:
        """Return name of the city."""
        return self._city.city_name()
