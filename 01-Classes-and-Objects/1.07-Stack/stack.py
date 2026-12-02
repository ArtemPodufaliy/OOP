
class Stack:
    """Клас для роботи зі стеком чисел."""

    def __init__(self):
        self.items = []  # Список елементів стеку

    # Додавання елемента
    def push(self, x):
        self.items.append(x)

    # Видалення останнього елемента
    def pop(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()

    # Перегляд останнього елемента
    def peek(self):
        if len(self.items) == 0:
            return None
        return self.items[-1]

    # Кількість елементів
    def size(self):
        return len(self.items)

    # Перевірка порожнього стеку
    def is_empty(self):
        return len(self.items) == 0


# Створення трьох стеків
st1 = Stack()
st2 = Stack()
st3 = Stack()

st1.push(10)
st1.push(20)
st2.push(100)

print("Останній елемент st1:", st1.peek())
print("Видалений елемент:", st1.pop())
print("Розмір st1:", st1.size())
print("Розмір st2:", st2.size())
print("Чи порожній st3:", st3.is_empty())
