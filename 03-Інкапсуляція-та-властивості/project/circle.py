import math


class Circle:
    """Circle that caches its area."""

    def __init__(self, radius: float):
        """Create a circle."""
        self._compute_count = 0
        self.radius = radius

    @property
    def radius(self) -> float:
        """Radius of the circle."""
        return self._radius

    @radius.setter
    def radius(self, value: float):
        """Set a positive radius and reset the cache."""
        if value <= 0:
            raise ValueError("Radius must be positive.")

        self._radius = value
        self._area = None

    @property
    def area(self) -> float:
        """Area, calculated only when the radius changes."""
        if self._area is None:
            self._area = math.pi * self.radius ** 2
            self._compute_count += 1

        return self._area

    @property
    def compute_count(self) -> int:
        """How many times the area was calculated."""
        return self._compute_count
