
"""Клас для роботи з датами."""

from datetime import date


class Date:
    """Представляє календарну дату."""

    def __init__(self, year=2026, month=1, day=1):
        """Створює та перевіряє дату."""
        if any(
            isinstance(x, bool) or not isinstance(x, int)
            for x in (year, month, day)
        ):
            raise ValueError("Потрібні цілі числа")

        try:
            date(year, month, day)
        except ValueError:
            raise ValueError("Некоректна дата")

        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, value):
        """Створює дату з рядка РРРР-ММ-ДД."""
        if not isinstance(value, str):
            raise ValueError("Потрібен рядок")

        try:
            if len(value) != 10:
                raise ValueError

            year, month, day = map(int, value.split("-"))

            if value != f"{year:04d}-{month:02d}-{day:02d}":
                raise ValueError

            return cls(year, month, day)
        except ValueError:
            raise ValueError("Неправильний формат дати")

    @staticmethod
    def is_leap(year):
        """Перевіряє високосний рік."""
        if isinstance(year, bool) or not isinstance(year, int):
            raise ValueError("Рік повинен бути цілим числом")

        return year % 400 == 0 or (
            year % 4 == 0 and year % 100 != 0
        )

    def days_in_month(self):
        """Повертає кількість днів у місяці."""
        days = [31, 28, 31, 30, 31, 30,
                31, 31, 30, 31, 30, 31]

        if self.month == 2 and self.is_leap(self.year):
            return 29

        return days[self.month - 1]


if __name__ == "__main__":
    date1 = Date(2024, 2, 15)
    date2 = Date.from_string("2026-12-02")
    date3 = Date(2025, 4, 10)

    print(date1.year, date1.month, date1.day)
    print(date2.year, date2.month, date2.day)
    print(date3.year, date3.month, date3.day)
    print("Днів у місяці:", date1.days_in_month())
    print("Високосний рік:", Date.is_leap(2024))

