
"""Клас для створення реєстру об'єктів."""


class Registry:
    """Зберігає всі створені записи."""

    _items = []

    def __init__(self, name):
        """Створює новий запис."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")

        self.name = name.strip()
        Registry._items.append(self)

    @classmethod
    def all(cls):
        """Повертає всі записи реєстру."""
        return cls._items.copy()

    @classmethod
    def find(cls, name):
        """Знаходить запис за ім'ям."""
        for item in cls._items:
            if item.name == name:
                return item

        return None

    @classmethod
    def clear(cls):
        """Очищає список усіх записів."""
        cls._items.clear()


if __name__ == "__main__":
    Registry.clear()

    person1 = Registry("Іван")
    person2 = Registry("Петро")
    person3 = Registry("Олена")

    print("Усі записи:")

    for item in Registry.all():
        print(item.name)

    result = Registry.find("Петро")

    if result:
        print("Знайдено:", result.name)

    Registry.clear()

    print("Кількість після очищення:", len(Registry.all()))

