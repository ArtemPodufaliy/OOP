
"""Завдання 13.10. Мініпроєкт Магазин.

Використано патерни Factory, Observer, Strategy,
Decorator та Command.
"""


class Product:
    """Базовий клас товару."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total_price(self):
        return self.price


class Book(Product):
    """Товар-книга з ПДВ 7%."""

    def total_price(self):
        return self.price * 1.07


class Electronics(Product):
    """Електроніка з ПДВ 20%."""

    def total_price(self):
        return self.price * 1.20


class ProductFactory:
    """Factory: створює товари різних типів."""

    @staticmethod
    def create(kind, name, price):
        if kind == "book":
            return Book(name, price)
        if kind == "electronics":
            return Electronics(name, price)
        raise ValueError("Невідомий тип товару")


class Cart:
    """Observer: повідомляє про зміни кошика."""

    def __init__(self):
        self.products = []
        self.observers = []

    def attach(self, observer):
        self.observers.append(observer)

    def notify(self, message):
        for observer in self.observers:
            observer(message)

    def add(self, product):
        self.products.append(product)
        self.notify(f"Додано товар: {product.name}")

    def remove(self, product):
        if product in self.products:
            self.products.remove(product)
            self.notify(f"Видалено товар: {product.name}")

    def total(self):
        return sum(p.total_price() for p in self.products)


class DiscountStrategy:
    """Базова стратегія знижки."""

    def apply(self, amount):
        return amount


class NoDiscount(DiscountStrategy):
    """Без знижки."""

    def apply(self, amount):
        return amount


class TenPercentDiscount(DiscountStrategy):
    """Знижка 10%."""

    def apply(self, amount):
        return amount * 0.90


class PackagingDecorator:
    """Decorator: додає вартість пакування."""

    def __init__(self, order, packaging_price=30):
        self.order = order
        self.packaging_price = packaging_price

    def total(self):
        return self.order.total() + self.packaging_price


class AddProductCommand:
    """Command: команда додавання товару."""

    def __init__(self, cart, product):
        self.cart = cart
        self.product = product

    def execute(self):
        self.cart.add(self.product)

    def undo(self):
        self.cart.remove(self.product)


class RemoveProductCommand:
    """Command: команда видалення товару."""

    def __init__(self, cart, product):
        self.cart = cart
        self.product = product

    def execute(self):
        self.cart.remove(self.product)

    def undo(self):
        self.cart.add(self.product)


class History:
    """Зберігає команди для скасування."""

    def __init__(self):
        self.commands = []
        self.undone = []

    def execute(self, command):
        command.execute()
        self.commands.append(command)
        self.undone.clear()

    def undo(self):
        if self.commands:
            command = self.commands.pop()
            command.undo()
            self.undone.append(command)

    def redo(self):
        if self.undone:
            command = self.undone.pop()
            command.execute()
            self.commands.append(command)


def main():
    cart = Cart()

    # Спостерігач кошика
    cart.attach(lambda message: print("Повідомлення:", message))

    # Створення товарів через Factory
    book = ProductFactory.create("book", "Python для початківців", 500)
    phone = ProductFactory.create("electronics", "Смартфон", 10000)

    # Додавання товарів через Command
    history = History()
    history.execute(AddProductCommand(cart, book))
    history.execute(AddProductCommand(cart, phone))

    print("\nСума товарів з ПДВ:", round(cart.total(), 2), "грн")

    # Застосування Strategy
    discount = TenPercentDiscount()
    discounted_total = discount.apply(cart.total())

    print("Сума зі знижкою 10%:", round(discounted_total, 2), "грн")

    # Додаткове пакування через Decorator
    packaged_order = PackagingDecorator(
        type("Order", (), {"total": lambda self: discounted_total})()
    )

    print("Сума з пакуванням:", round(packaged_order.total(), 2), "грн")

    # Перевірка скасування останньої команди
    print("\nСкасування останньої дії:")
    history.undo()
    print("Товарів у кошику:", len(cart.products))

    # Повернення скасованої дії
    print("\nПовторення скасованої дії:")
    history.redo()
    print("Товарів у кошику:", len(cart.products))


if __name__ == "__main__":
    main()

