
from collections.abc import MutableMapping


class Inventory(MutableMapping):
    """Склад, який працює як словник."""

    def __init__(self):
        self.items = {}

    def __getitem__(self, key):
        return self.items[key]

    def __setitem__(self, key, value):
        # Кількість товару не може бути від'ємною
        if value < 0:
            raise ValueError("Кількість не може бути від'ємною")

        self.items[key] = value

    def __delitem__(self, key):
        del self.items[key]

    def __iter__(self):
        return iter(self.items)

    def __len__(self):
        return len(self.items)

