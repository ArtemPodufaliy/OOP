
"""Приклад множинного успадкування."""


class Movement:
    """Базовий клас для способів пересування."""

    def move(self):
        return []


class Flyer(Movement):
    """Клас для тих, хто літає."""

    def move(self):
        return super().move() + ["літає"]


class Swimmer(Movement):
    """Клас для тих, хто плаває."""

    def move(self):
        return super().move() + ["плаває"]


class Walker(Movement):
    """Клас для тих, хто ходить."""

    def move(self):
        return super().move() + ["ходить"]


class Duck(Flyer, Swimmer, Walker):
    """Качка, яка може використовувати три способи пересування."""

    def move(self):
        return super().move()


if __name__ == "__main__":
    duck = Duck()

    print("Способи пересування:", duck.move())
    print("Порядок пошуку методів:")

    for class_name in Duck.mro():
        print(class_name.__name__)

