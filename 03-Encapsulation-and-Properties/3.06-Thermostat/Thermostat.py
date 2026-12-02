
"""Клас для керування температурою."""


class Thermostat:
    """Зберігає цільову температуру."""

    def __init__(self, min_t, max_t, target):
        """Створює термостат із заданими межами."""
        if not all(
            isinstance(x, (int, float)) and not isinstance(x, bool)
            for x in (min_t, max_t)
        ):
            raise ValueError("Межі повинні бути числами")

        if min_t > max_t:
            raise ValueError("Мінімальна температура більша за максимальну")

        self._min_t = min_t
        self._max_t = max_t
        self.target = target

    @property
    def target(self):
        """Повертає цільову температуру."""
        return self._target

    @target.setter
    def target(self, value):
        """Встановлює температуру в допустимих межах."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Температура повинна бути числом")

        # Обмежуємо значення мінімумом і максимумом
        self._target = max(self._min_t, min(value, self._max_t))

    def heating_needed(self, current):
        """Перевіряє, чи потрібно нагрівати приміщення."""
        if isinstance(current, bool) or not isinstance(current, (int, float)):
            raise ValueError("Поточна температура повинна бути числом")

        return current < self._target


if __name__ == "__main__":
    thermostat1 = Thermostat(10, 30, 22)
    thermostat2 = Thermostat(5, 25, 28)
    thermostat3 = Thermostat(15, 35, 18)

    print("Перша температура:", thermostat1.target)
    print("Друга температура:", thermostat2.target)
    print("Третя температура:", thermostat3.target)

    print("Чи потрібно нагрівати:", thermostat1.heating_needed(18))

