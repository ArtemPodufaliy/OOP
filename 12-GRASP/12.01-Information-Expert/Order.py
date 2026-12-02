
class Product:
    """Зберігає інформацію про товар."""

    def __init__(self, name, price):
        """Створює товар із назвою та ціною."""
        self.name = name
        self.price = price


class OrderLine:
    """Information Expert: рахує суму рядка, бо має товар і його кількість."""

    def __init__(self, product, qty):
        """Створює позицію замовлення."""
        if qty <= 0:
            raise ValueError("Кількість має бути більшою за нуль")

        self.product = product
        self.qty = qty

    def subtotal(self):
        """Повертає вартість усіх одиниць товару."""
        return self.product.price * self.qty


class Order:
    """Information Expert: розраховує загальну суму, бо знає позиції та знижку."""

    def __init__(self, discount_pct=0):
        """Створює замовлення зі знижкою."""
        if not 0 <= discount_pct <= 100:
            raise ValueError("Некоректна знижка")

        self.discount_pct = discount_pct
        self._lines = []

    def add(self, product, qty):
        """Додає нову позицію до замовлення."""
        self._lines.append(OrderLine(product, qty))

    def total(self):
        """Рахує суму замовлення з урахуванням знижки."""
        subtotal = sum(line.subtotal() for line in self._lines)
        return subtotal * (1 - self.discount_pct / 100)


if __name__ == "__main__":
    phone = Product("Телефон", 10000)
    headphones = Product("Навушники", 2000)

    order = Order(10)
    order.add(phone, 1)
    order.add(headphones, 2)

    assert order.total() == 12600
    assert OrderLine(phone, 2).subtotal() == 20000
    assert Order().total() == 0

    print("Сума замовлення:", order.total())
    print("Усі 3 перевірки пройдено")

