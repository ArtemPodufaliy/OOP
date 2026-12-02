
"""Ієрархія транспортних засобів."""


class Vehicle:
    """Базовий клас транспортного засобу."""

    def __init__(self, brand, speed):
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("Потрібно вказати марку")

        if not isinstance(speed, (int, float)) or isinstance(speed, bool) or speed < 0:
            raise ValueError("Швидкість не може бути від'ємною")

        self.brand = brand.strip()
        self.speed = speed

    def wheels(self):
        return 0

    def describe(self):
        return f"Марка: {self.brand}, швидкість: {self.speed} км/год"


class Car(Vehicle):
    """Легковий автомобіль."""

    def __init__(self, brand, speed):
        super().__init__(brand, speed)

    def wheels(self):
        return 4

    def describe(self):
        return super().describe() + ", коліс: 4"


class Bike(Vehicle):
    """Мотоцикл."""

    def __init__(self, brand, speed):
        super().__init__(brand, speed)

    def wheels(self):
        return 2

    def describe(self):
        return super().describe() + ", коліс: 2"


class Truck(Vehicle):
    """Вантажний автомобіль."""

    def __init__(self, brand, speed, capacity):
        super().__init__(brand, speed)

        if not isinstance(capacity, (int, float)) or isinstance(capacity, bool) or capacity < 0:
            raise ValueError("Вантажопідйомність не може бути від'ємною")

        self.capacity = capacity

    def wheels(self):
        return 6

    def describe(self):
        return super().describe() + f", коліс: 6, вантажопідйомність: {self.capacity} т"


if __name__ == "__main__":
    vehicles = [
        Car("Toyota", 180),
        Bike("Kawasaki", 160),
        Truck("Volvo", 100, 15)
    ]

    for vehicle in vehicles:
        print(vehicle.describe())

