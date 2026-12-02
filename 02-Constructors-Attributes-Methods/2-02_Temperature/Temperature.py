
"""Клас для роботи з температурою."""


class Temperature:
    """Зберігає температуру в градусах Цельсія."""

    def __init__(self, celsius=0):
        """Створює об'єкт температури."""
        if not self.is_valid(celsius):
            raise ValueError("Некоректна температура")

        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        """Створює температуру з Фаренгейтів."""
        if isinstance(f, bool) or not isinstance(f, (int, float)):
            raise ValueError("Некоректне значення")

        return cls((f - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, k):
        """Створює температуру з Кельвінів."""
        if isinstance(k, bool) or not isinstance(k, (int, float)) or k < 0:
            raise ValueError("Некоректне значення Кельвінів")

        return cls(k - 273.15)

    def to_fahrenheit(self):
        """Перетворює Цельсії у Фаренгейти."""
        return self.celsius * 9 / 5 + 32

    @staticmethod
    def is_valid(c):
        """Перевіряє допустимість температури."""
        return (
            not isinstance(c, bool)
            and isinstance(c, (int, float))
            and c >= -273.15
        )


if __name__ == "__main__":
    temp1 = Temperature(25)
    temp2 = Temperature.from_fahrenheit(100)
    temp3 = Temperature.from_kelvin(300)

    print(temp1.celsius)
    print(temp2.celsius)
    print(temp3.celsius)
    print("Фаренгейти:", temp1.to_fahrenheit())

