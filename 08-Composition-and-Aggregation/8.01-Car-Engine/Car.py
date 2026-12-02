
"""Автомобіль та його двигун."""


class Engine:
    """Двигун автомобіля; створюється та належить Car (композиція)."""

    def __init__(self, power):
        if not isinstance(power, (int, float)) or isinstance(power, bool) or power <= 0:
            raise ValueError("Потужність має бути додатною")
        self.power = power
        self._running = False

    @property
    def is_running(self):
        return self._running

    def start(self):
        self._running = True

    def stop(self):
        self._running = False


class Car:
    """Автомобіль володіє власним двигуном (композиція)."""

    def __init__(self, engine_power):
        self._engine = Engine(engine_power)
        self._mileage = 0.0

    @property
    def mileage(self):
        return self._mileage

    @property
    def engine_running(self):
        return self._engine.is_running

    def start(self):
        self._engine.start()

    def stop(self):
        self._engine.stop()

    def drive(self, km):
        if not self._engine.is_running:
            raise RuntimeError("Спочатку потрібно запустити двигун")
        if not isinstance(km, (int, float)) or isinstance(km, bool) or km < 0:
            raise ValueError("Відстань має бути невід'ємним числом")
        self._mileage += km


if __name__ == "__main__":
    car = Car(120)
    car.start()
    car.drive(15)
    print("Пробіг:", car.mileage)

