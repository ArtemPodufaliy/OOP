class Animal:
    """Base animal with a name."""

    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        raise NotImplementedError

    def intro(self) -> str:
        return f"I am {self.name}. {self.speak()}"
