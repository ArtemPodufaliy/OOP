from project.task_5_1.animal import Animal


class Cow(Animal):
    """Cow is an animal that says 'Moo!'."""

    def speak(self) -> str:
        return "Moo!"
