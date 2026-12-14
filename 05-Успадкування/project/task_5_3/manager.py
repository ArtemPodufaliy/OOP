from project.task_5_3.employee import Employee


class Manager(Employee):
    """Employee that gets a bonus."""

    def __init__(self, name: str, rate: float, bonus: float):
        super().__init__(name, rate)
        self.bonus = bonus

    def pay(self) -> float:
        return super().pay() + self.bonus
