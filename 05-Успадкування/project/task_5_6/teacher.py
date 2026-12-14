from project.task_5_6.person import Person


class Teacher(Person):
    """Person that works at a department."""

    def __init__(self, surname: str, age: int, department: str):
        super().__init__(surname, age)
        self.department = department

    def info(self) -> str:
        return f"{super().info()}, department {self.department}"
