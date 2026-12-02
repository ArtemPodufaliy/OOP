
"""Стек на основі внутрішнього списку."""


class Stack:
    """Стек делегує зберігання приватному списку (композиція)."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("Стек порожній")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("Стек порожній")
        return self._items[-1]

    def size(self):
        return len(self._items)


if __name__ == "__main__":
    stack = Stack()
    stack.push(10)
    stack.push(20)

    print(stack.peek(), stack.pop(), stack.size())

