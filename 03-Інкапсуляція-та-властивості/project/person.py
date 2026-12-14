class Person:
    """Person with a validated name and age."""

    MAX_AGE = 150
    ADULT_AGE = 18

    def __init__(self, name: str, age: int):
        """Create a person."""
        self.name = name
        self.age = age

    @property
    def name(self) -> str:
        """Name without spaces around it."""
        return self._name

    @name.setter
    def name(self, value: str):
        """Set a name that is not empty."""
        value = value.strip()

        if not value:
            raise ValueError("Name can't be empty.")

        self._name = value

    @property
    def age(self) -> int:
        """Age in years."""
        return self._age

    @age.setter
    def age(self, value: int):
        """Set an age from 0 to 150."""
        if value < 0 or value > self.MAX_AGE:
            raise ValueError("Age must be between 0 and 150.")

        self._age = value

    @property
    def is_adult(self) -> bool:
        """Whether the person is an adult."""
        return self.age >= self.ADULT_AGE
