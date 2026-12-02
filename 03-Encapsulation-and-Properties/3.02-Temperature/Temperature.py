
"""Клас для роботи з температурою."""


class Temperature:
    """Зберігає температуру в градусах Цельсія."""

    def __init__(self, celsius=0):
        """Створює об'єкт температури."""
        self.celsius = celsius

    @property
    def celsius(self):
        """Повертає температуру в Цельсіях."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Перевіряє та встановлює температуру."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Температура повинна бути числом")

        if value < -273.15:
            raise ValueError("Температура нижча абсолютного нуля")

        self._celsius = value

    @property
    def fahrenheit(self):
        """Перетворює температуру у Фаренгейти."""
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        """Встановлює температуру у Фаренгейтах."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Температура повинна бути числом")

        self.celsius = (value - 32) * 5 / 9


if __name__ == "__main__":
    temp1 = Temperature(25)
    temp2 = Temperature(0)
    temp3 = Temperature(100)

    print("Цельсії:", temp1.celsius)
    print("Фаренгейти:", temp1.fahrenheit)

    temp1.fahrenheit = 212
    print("Нова температура:", temp1.celsius)

