class TypedList:
    """List that accepts items of only one type."""

    def __init__(self, item_type: type):
        """Create an empty list for the type."""
        self.item_type = item_type
        self._items = []

    def append(self, item):
        """Add an item of the correct type."""
        if not isinstance(item, self.item_type):
            raise TypeError(f"Expected {self.item_type.__name__}.")

        self._items.append(item)

    def __getitem__(self, index: int):
        """Return item by index."""
        return self._items[index]

    def __len__(self) -> int:
        """Return number of items."""
        return len(self._items)
