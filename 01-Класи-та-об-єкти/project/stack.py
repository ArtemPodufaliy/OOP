class Stack:
    """Stack of integers."""

    def __init__(self):
        self._items: list[int] = []

    def push(self, item: int):
        self._items.append(item)

    def pop(self) -> int | None:
        if self.is_empty():
            return None

        return self._items.pop()

    def peek(self) -> int | None:
        if self.is_empty():
            return None

        return self._items[-1]

    def size(self) -> int:
        return len(self._items)

    def is_empty(self) -> bool:
        return not self._items
