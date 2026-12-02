
class Cart:
    """Клас для роботи з кошиком покупок."""

    def __init__(self):
        self.items = {}

    def add(self, name, price):
        # Додаємо товар або збільшуємо його кількість
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        if name in self.items:
            self.items[name] += price
        else:
            self.items[name] = price

    def remove(self, name):
        # Видаляємо товар, якщо він є в кошику
        if name in self.items:
            del self.items[name]

    def total(self):
        # Підраховуємо загальну вартість
        return sum(self.items.values())

