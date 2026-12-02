
class Product:
    """Клас для роботи з товаром."""

    def __init__(self, name, price, discount=0):
        self.name = name
        self.price = price
        self.discount = discount

    # Обчислення ціни зі знижкою
    def final_price(self):
        return self.price - self.price * self.discount / 100

    # Встановлення знижки
    def set_discount(self, p):
        if p < 0 or p > 100:
            raise ValueError("Знижка має бути від 0 до 100")
        self.discount = p

    # Загальна вартість кількох товарів
    def total(self, qty):
        return self.final_price() * qty


# Створення трьох товарів
p1 = Product("Телефон", 10000, 10)
p2 = Product("Навушники", 2000)
p3 = Product("Миша", 500, 20)

print("Ціна телефону:", p1.final_price())
print("Вартість трьох навушників:", p2.total(3))
print("Ціна миші:", p3.final_price())

p2.set_discount(15)
print("Нова ціна навушників:", p2.final_price())
