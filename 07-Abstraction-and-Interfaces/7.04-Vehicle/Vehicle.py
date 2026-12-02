
"""Різні види транспорту."""
from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Базовий транспорт."""

    @property
    @abstractmethod
    def max_speed(self):
        pass

    def travel_time(self, km):
        """Час у годинах для заданої відстані."""
        if not isinstance(km, (int, float)) or isinstance(km, bool) or km < 0:
            raise ValueError("Відстань має бути невід'ємним числом")
        if km == 0:
            return 0
        return km / self.max_speed


class Car(Vehicle):
    """Легковий автомобіль."""

    @property
    def max_speed(self):
        return 100


class Bicycle(Vehicle):
    """Велосипед."""

    @property
    def max_speed(self):
        return 20


class Plane(Vehicle):
    """Літак."""

    @property
    def max_speed(self):
        return 800


if __name__ == "__main__":
    for vehicle in (Car(), Bicycle(), Plane()):
        print(type(vehicle).__name__, vehicle.travel_time(200))

