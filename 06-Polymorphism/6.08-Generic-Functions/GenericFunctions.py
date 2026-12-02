
"""Робота з різними типами даних та типізованими списками."""


def largest(items, key=None):
    """Повертає найбільший елемент списку."""
    if not items:
        return None

    return max(items, key=key)


class Product:
    """Клас товару з ціною для порівняння."""

    def __init__(self, name, price):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Потрібно вказати назву товару")

        if not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        self.name = name.strip()
        self.price = price

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented

        return self.price < other.price

    def __repr__(self):
        return f"Product({self.name!r}, {self.price})"


class TypedList(list):
    """Список, який приймає тільки елементи заданого типу."""

    def __init__(self, item_type, items=None):
        if not isinstance(item_type, type):
            raise TypeError("Потрібно передати тип")

        self.item_type = item_type

        if items is None:
            items = []

        # Перевіряємо всі початкові елементи
        if any(not isinstance(item, self.item_type) for item in items):
            raise TypeError("Елемент має неправильний тип")

        super().__init__(items)

    def append(self, item):
        if not isinstance(item, self.item_type):
            raise TypeError("Елемент має неправильний тип")

        super().append(item)

    def extend(self, items):
        items = list(items)

        if any(not isinstance(item, self.item_type) for item in items):
            raise TypeError("Елемент має неправильний тип")

        super().extend(items)

    def insert(self, index, item):
        if not isinstance(item, self.item_type):
            raise TypeError("Елемент має неправильний тип")

        super().insert(index, item)

    def __setitem__(self, index, value):
        # Окремо перевіряємо звичайний елемент і зріз
        if isinstance(index, slice):
            value = list(value)
            if any(not isinstance(item, self.item_type) for item in value):
                raise TypeError("Елемент має неправильний тип")
        elif not isinstance(value, self.item_type):
            raise TypeError("Елемент має неправильний тип")

        super().__setitem__(index, value)


if __name__ == "__main__":
    numbers = [4, 10, 2, 8]
    words = ["яблуко", "банан", "груша"]

    products = [
        Product("Телефон", 12000),
        Product("Ноутбук", 25000),
        Product("Навушники", 3000)
    ]

    print("Найбільше число:", largest(numbers))
    print("Найбільше слово:", largest(words))
    print("Найдорожчий товар:", largest(products))

    typed_numbers = TypedList(int, [1, 2, 3])
    typed_numbers.append(4)

    print("Типізований список:", typed_numbers)

