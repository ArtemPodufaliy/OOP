class File:
    """File that belongs to a folder (composition)."""

    def __init__(self, name: str, size: int):
        if size < 0:
            raise ValueError("Size can't be negative.")

        self._name = name
        self._size = size

    @property
    def name(self) -> str:
        return self._name

    def total_size(self) -> int:
        return self._size

    def count_files(self) -> int:
        return 1

    def find(self, name: str) -> str | None:
        return self.name if self.name == name else None
