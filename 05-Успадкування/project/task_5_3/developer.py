from project.task_5_3.employee import Employee


class Developer(Employee):
    """Employee with an extra payment for every level."""

    LEVEL_BONUS = 1000

    def __init__(self, name: str, rate: float, level: int):
        super().__init__(name, rate)
        self.level = level

    def pay(self) -> float:
        return super().pay() + self.level * self.LEVEL_BONUS
