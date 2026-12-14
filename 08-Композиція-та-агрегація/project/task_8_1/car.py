from project.task_8_1.engine import Engine


class Car:
    """Car owns its engine (composition)."""

    def __init__(self, power: int):
        self._engine = Engine(power)
        self._mileage = 0.0

    @property
    def mileage(self) -> float:
        return self._mileage

    @property
    def is_running(self) -> bool:
        return self._engine.is_running

    def start(self):
        self._engine.start()

    def stop(self):
        self._engine.stop()

    def drive(self, km: float):
        if km < 0:
            raise ValueError("Distance can't be negative.")

        if not self.is_running:
            raise RuntimeError("Can't drive with engine off.")

        self._mileage += km
