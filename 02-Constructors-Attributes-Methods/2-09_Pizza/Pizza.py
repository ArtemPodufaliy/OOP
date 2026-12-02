
"""Клас для створення піци."""


class Pizza:
    """Представляє піцу з добавками."""

    def __init__(self, size=30, toppings=None):
        """Створює піцу."""
        if isinstance(size, bool) or not isinstance(size, int) or size <= 0:
            raise ValueError("Некоректний розмір піци")

        if toppings is None:
            toppings = []

        if not isinstance(toppings, list):
            raise ValueError("Добавки повинні бути списком")

        if any(not isinstance(item, str) or not item.strip()
               for item in toppings):
            raise ValueError("Некоректна назва добавки")

        self.size = size
        self.toppings = toppings.copy()

    def add(self, topping):
        """Додає добавку до піци."""
        if not isinstance(topping, str) or not topping.strip():
            raise ValueError("Назва добавки не може бути порожньою")

        self.toppings.append(topping.strip())
        return self

    def price(self):
        """Обчислює ціну піци."""
        return self.size * 5 + len(self.toppings) * 10


if __name__ == "__main__":
    pizza1 = Pizza()
    pizza2 = Pizza(40)
    pizza3 = Pizza(25)

    pizza1.add("Сир").add("Гриби")
    pizza2.add("Оливки")
    pizza3.add("Кукурудза")

    print("Перша піца:", pizza1.toppings, pizza1.price())
    print("Друга піца:", pizza2.toppings, pizza2.price())
    print("Третя піца:", pizza3.toppings, pizza3.price())

