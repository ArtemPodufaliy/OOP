class Bag:
    """Multiset: every item can be stored several times."""

    def __init__(self, items=()):
        self._counts: dict = {}

        for item in items:
            self[item] += 1

    def __getitem__(self, item) -> int:
        return self._counts.get(item, 0)

    def __setitem__(self, item, count: int):
        if count < 0:
            raise ValueError("Count can't be negative.")

        if count == 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = count

    def __len__(self):
        return sum(self._counts.values())

    def __contains__(self, item):
        return item in self._counts

    def __iter__(self):
        for item, count in self._counts.items():
            for _ in range(count):
                yield item

    def __add__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented

        return Bag([*self, *other])

    def __eq__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented

        return self._counts == other._counts

    def __str__(self):
        return ", ".join(map(str, self))

    def __repr__(self):
        return f"Bag({list(self)})"
