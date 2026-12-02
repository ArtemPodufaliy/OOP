
class Car:
    """Клас для роботи з автомобілем і пальним."""

    def __init__(self, brand, tank_capacity, fuel, consumption):
        self.brand = brand
        self.tank_capacity = tank_capacity
        self.fuel = fuel
        self.consumption = consumption

    # Заправлення автомобіля
    def refuel(self, l):
        self.fuel += l

        # Бак не може містити більше пального за свою місткість
        if self.fuel > self.tank_capacity:
            self.fuel = self.tank_capacity

    # Рух автомобіля
    def drive(self, km):
        possible = self.fuel / self.consumption * 100

        # Визначаємо фактичну відстань
        if km > possible:
            km = possible

        # Витрачаємо пальне
        self.fuel -= km * self.consumption / 100

        return km

    # Залишок запасу ходу
    def range_left(self):
        return self.fuel / self.consumption * 100


# Створення трьох автомобілів
c1 = Car("Volkswagen", 60, 30, 8)
c2 = Car("BMW", 70, 40, 10)
c3 = Car("Opel", 50, 20, 7)

print("Запас ходу c1:", c1.range_left(), "км")
print("Пройдена відстань:", c1.drive(200), "км")

c2.refuel(20)

print("Пальне у c2:", c2.fuel, "л")
print("Запас ходу c3:", c3.range_left(), "км")
