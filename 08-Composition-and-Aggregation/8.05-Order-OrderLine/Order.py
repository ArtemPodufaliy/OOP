
"""Замовлення та його рядки."""


class OrderLine:
    """Рядок створюється та належить одному Order (композиція)."""

    def __init__(self, product, qty):
        if not isinstance(product, str) or not product.strip():
            raise ValueError("Назва товару не може бути порожньою")
        if not isinstance(qty, int) or isinstance(qty, bool) or qty <= 0:
            raise ValueError("Кількість має бути додатним цілим числом")

        self._product = product
        self._qty = qty

    @property
    def product(self):
        return self._product

    @property
    def qty(self):
        return self._qty

    def _add_qty(self, qty):
        self._qty += qty


class Order:
    """Замовлення створює та контролює власні рядки (композиція)."""

    def __init__(self):
        self._lines = []

    def add(self, product, qty):
        # Перевіряємо дані через тимчасовий рядок
        new_line = OrderLine(product, qty)

        for line in self._lines:
            if line.product == product:
                line._add_qty(qty)
                return

        self._lines.append(new_line)

    def total(self, prices):
        if not isinstance(prices, dict):
            raise TypeError("Ціни мають бути словником")

        total = 0
        for line in self._lines:
            if line.product not in prices:
                raise KeyError(line.product)

            price = prices[line.product]
            if not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0:
                raise ValueError("Ціна має бути невід'ємною")

            total += price * line.qty

        return total

    def lines(self):
        # Повертаємо незмінне представлення рядків
        return tuple((line.product, line.qty) for line in self._lines)


if __name__ == "__main__":
    order = Order()
    order.add("Хліб", 2)
    order.add("Хліб", 1)
    order.add("Молоко", 2)

    print(order.lines())
    print(order.total({"Хліб": 30, "Молоко": 40}))

