from project.task_5_2.vehicle import Vehicle


class Bike(Vehicle):
    """Vehicle with two wheels."""

    def wheels(self) -> int:
        return 2

    def describe(self) -> str:
        return f"Bike: {super().describe()}"
