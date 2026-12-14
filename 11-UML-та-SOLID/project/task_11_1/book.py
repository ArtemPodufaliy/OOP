class Book:
    """Book that can be lent."""

    def __init__(self, title: str):
        self.title = title
        self._available = True

    @property
    def available(self) -> bool:
        return self._available

    def mark_lent(self):
        self._available = False

    def mark_returned(self):
        self._available = True
