
class LightSwitch:
    """Клас вимикача світла."""

    def __init__(self):
        self.state = False  # Спочатку вимкнено
        self.count = 0      # Кількість перемикань

    # Зміна стану вимикача
    def toggle(self):
        self.state = not self.state
        self.count += 1

    # Перевірка стану
    def is_on(self):
        return self.state

    # Кількість перемикань
    def switches(self):
        return self.count


# Створення трьох вимикачів
l1 = LightSwitch()
l2 = LightSwitch()
l3 = LightSwitch()

l1.toggle()
l1.toggle()
l2.toggle()

print("Вимикач 1 увімкнений:", l1.is_on())
print("Кількість перемикань l1:", l1.switches())
print("Вимикач 2 увімкнений:", l2.is_on())
print("Вимикач 3 увімкнений:", l3.is_on())
