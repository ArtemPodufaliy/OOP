
"""Клас для зберігання інформації про людину."""


class Person:
    """Представляє людину."""

    def __init__(self, first_name="", last_name=""):
        """Створює людину з ім'ям та прізвищем."""
        if not isinstance(first_name, str) or not isinstance(last_name, str):
            raise ValueError("Ім'я та прізвище повинні бути рядками")

        if not first_name.strip() or not last_name.strip():
            raise ValueError("Ім'я та прізвище не можуть бути порожніми")

        self.first_name = first_name.strip()
        self.last_name = last_name.strip()

    @classmethod
    def from_full_name(cls, value):
        """Створює людину з повного імені."""
        if not isinstance(value, str):
            raise ValueError("Потрібен рядок")

        parts = value.split()

        if len(parts) != 2:
            raise ValueError("Потрібно вказати ім'я та прізвище")

        return cls(parts[0], parts[1])

    def full_name(self):
        """Повертає повне ім'я."""
        return f"{self.first_name} {self.last_name}"

    def initials(self):
        """Повертає ініціали людини."""
        return (
            f"{self.first_name[0].upper()}."
            f"{self.last_name[0].upper()}."
        )


if __name__ == "__main__":
    person1 = Person("Іван", "Коваль")
    person2 = Person.from_full_name("Петро Шевченко")
    person3 = Person("Олена", "Бондар")

    print(person1.full_name(), person1.initials())
    print(person2.full_name(), person2.initials())
    print(person3.full_name(), person3.initials())

