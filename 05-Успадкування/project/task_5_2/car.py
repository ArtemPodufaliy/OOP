from project.task_5_2.vehicle import Vehicle


class Car(Vehicle):
    """Vehicle with four wheels."""

    def wheels(self) -> int:
        return 4

    def describe(self) -> str:
        return f"Car: {super().describe()}"
