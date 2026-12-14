class Item:
    """Game item with a name and a weight."""

    def __init__(self, name: str, weight: float):
        if weight < 0:
            raise ValueError("Weight can't be negative.")

        self.name = name
        self.weight = weight
