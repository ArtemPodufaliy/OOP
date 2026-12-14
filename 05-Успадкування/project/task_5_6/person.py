class Person:
    """Person with a surname and an age."""

    def __init__(self, surname: str, age: int):
        self.surname = surname
        self.age = age

    def info(self) -> str:
        return f"{self.surname}, {self.age}"
