
"""Класи для роботи зі стеком."""


class Stack:
    """Звичайний стек, який працює за принципом LIFO."""

    def __init__(self):
        self.items = []

    def push(self, item):
        """Додає елемент у стек."""
        self.items.append(item)

    def pop(self):
        """Забирає останній доданий елемент."""
        if not self.items:
            raise IndexError("Стек порожній")

        return self.items.pop()

    def __len__(self):
        return len(self.items)


class LimitedStack(Stack):
    """Стек з обмеженою кількістю елементів."""

    def __init__(self, max_size):
        super().__init__()

        if not isinstance(max_size, int) or isinstance(max_size, bool) or max_size <= 0:
            raise ValueError("Розмір повинен бути більшим за нуль")

        self.max_size = max_size

    def push(self, item):
        if len(self.items) >= self.max_size:
            raise OverflowError("Стек переповнений")

        super().push(item)


class CountingStack(LimitedStack):
    """Стек, який рахує успішні додавання елементів."""

    def __init__(self, max_size):
        super().__init__(max_size)
        self.push_count = 0

    def push(self, item):
        # Спочатку додаємо елемент, потім збільшуємо лічильник
        super().push(item)
        self.push_count += 1


if __name__ == "__main__":
    stack = CountingStack(3)

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print("Кількість елементів:", len(stack))
    print("Кількість додавань:", stack.push_count)
    print("Видалений елемент:", stack.pop())

