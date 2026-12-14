from project.task_5_6.person import Person


class Student(Person):
    """Person that studies in a group."""

    def __init__(self, surname: str, age: int, group: str):
        super().__init__(surname, age)
        self.group = group

    def info(self) -> str:
        return f"{super().info()}, group {self.group}"
