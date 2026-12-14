from project.task_5_1.animal import Animal


class Dog(Animal):
    """Dog is an animal that says 'Woof!'."""

    def speak(self) -> str:
        return "Woof!"
