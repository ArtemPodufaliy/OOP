
class SortedList:
    """Список, який автоматично зберігає елементи за зростанням."""

    def __init__(self):
        self.items = []

    def add(self, value):
        # Додаємо значення та сортуємо список
        self.items.append(value)
        self.items.sort()

    def remove(self, value):
        # Видаляємо значення зі списку
        self.items.remove(value)

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return iter(self.items)

    def __getitem__(self, index):
        return self.items[index]

    def __contains__(self, value):
        return value in self.items

