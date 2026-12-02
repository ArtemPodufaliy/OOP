
"""Клас для зберігання даних людини."""


class Person:
    """Представляє людину."""

    def __init__(self, name, age):
        """Створює об'єкт людини."""
        self.name = name
        self.age = age

    @property
    def name(self):
        """Повертає ім'я."""
        return self._name

    @name.setter
    def name(self, value):
        """Перевіряє та встановлює ім'я."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Ім'я не може бути порожнім")

        self._name = value.strip()

    @property
    def age(self):
        """Повертає вік."""
        return self._age

    @age.setter
    def age(self, value):
        """Перевіряє та встановлює вік."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("Вік повинен бути цілим числом")

        if value < 0 or value > 150:
            raise ValueError("Некоректний вік")

        self._age = value

    @property
    def is_adult(self):
        """Перевіряє, чи людина повнолітня."""
        return self._age >= 18


if __name__ == "__main__":
    person1 = Person("Іван", 20)
    person2 = Person("Олена", 16)
    person3 = Person("Петро", 35)

    print(person1.name, person1.age, person1.is_adult)
    print(person2.name, person2.age, person2.is_adult)
    print(person3.name, person3.age, person3.is_adult)

