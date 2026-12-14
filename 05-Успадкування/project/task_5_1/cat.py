from project.task_5_1.animal import Animal


class Cat(Animal):
    """Cat is an animal that says 'Meow!'."""

    def speak(self) -> str:
        return "Meow!"
