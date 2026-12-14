class Box:
    """Box that is compared by its volume."""

    def __init__(self, volume: float):
        """Create a box."""
        self.volume = volume

    def __lt__(self, other: "Box") -> bool:
        """Compare boxes by volume."""
        return self.volume < other.volume
