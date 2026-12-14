class Stack:
    """Last in, first out collection."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("Stack is empty.")

        return self._items.pop()

    def size(self) -> int:
        return len(self._items)
