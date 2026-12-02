
class Counter:
    """Клас простого лічильника."""

    def __init__(self):
        self.count = 0  # Початкове значення

    # Збільшення лічильника
    def increment(self):
        self.count += 1

    # Зменшення, але не нижче нуля
    def decrement(self):
        if self.count > 0:
            self.count -= 1

    # Скидання лічильника
    def reset(self):
        self.count = 0

    # Отримання значення
    def value(self):
        return self.count


# Створення трьох лічильників
c1 = Counter()
c2 = Counter()
c3 = Counter()

c1.increment()
c1.increment()
c2.increment()

print("Лічильник 1:", c1.value())
print("Лічильник 2:", c2.value())
print("Лічильник 3:", c3.value())

c1.reset()
print("Після скидання:", c1.value())
