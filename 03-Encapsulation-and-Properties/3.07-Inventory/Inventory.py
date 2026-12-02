
"""Клас для обліку товарів на складі."""


class Inventory:
    """Зберігає товари та їх кількість."""

    def __init__(self):
        """Створює порожній склад."""
        self._items = {}

    def add(self, name, qty):
        """Додає товар на склад."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Некоректна назва товару")

        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError("Кількість повинна бути додатним числом")

        name = name.strip()

        # Додаємо кількість до наявного товару
        self._items[name] = self._items.get(name, 0) + qty

    def remove(self, name, qty):
        """Видаляє товар зі складу."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Некоректна назва товару")

        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError("Кількість повинна бути додатною")

        name = name.strip()

        if qty > self._items.get(name, 0):
            raise ValueError("Недостатньо товару на складі")

        self._items[name] -= qty

        # Видаляємо товар, якщо його більше немає
        if self._items[name] == 0:
            del self._items[name]

    def quantity(self, name):
        """Повертає кількість конкретного товару."""
        return self._items.get(name, 0)

    def items(self):
        """Повертає копію списку товарів."""
        return self._items.copy()


if __name__ == "__main__":
    inventory1 = Inventory()
    inventory2 = Inventory()

    inventory1.add("Телефон", 5)
    inventory1.add("Ноутбук", 3)
    inventory1.add("Телефон", 2)

    inventory2.add("Мишка", 10)

    inventory1.remove("Телефон", 1)

    print("Перший склад:", inventory1.items())
    print("Другий склад:", inventory2.items())
    print("Телефонів залишилося:", inventory1.quantity("Телефон"))

