from project.task_5_2.vehicle import Vehicle


class Truck(Vehicle):
    """Vehicle with six wheels that carries cargo."""

    def __init__(self, brand: str, speed: float, capacity: float):
        super().__init__(brand, speed)

        if capacity < 0:
            raise ValueError("Capacity can't be negative.")

        self.capacity = capacity

    def wheels(self) -> int:
        return 6

    def describe(self) -> str:
        return f"Truck: {super().describe()}, {self.capacity} t"
