
"""Приклад успадкування класів тварин."""


class Animal:
    """Базовий клас для всіх тварин."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")

        self.name = name.strip()

    def speak(self):
        """Звук тварини."""
        return "Я видаю звук"

    def intro(self):
        # Викликається метод speak() конкретної тварини
        return f"Мене звати {self.name}. {self.speak()}"


class Dog(Animal):
    """Клас собаки."""

    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return "Гав-гав!"


class Cat(Animal):
    """Клас кота."""

    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return "Няв!"


class Cow(Animal):
    """Клас корови."""

    def __init__(self, name):
        super().__init__(name)

    def speak(self):
        return "Му-у!"


if __name__ == "__main__":
    animals = [
        Dog("Рекс"),
        Cat("Мурчик"),
        Cow("Бурьонка")
    ]

    for animal in animals:
        print(animal.intro())

