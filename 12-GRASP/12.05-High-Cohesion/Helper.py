
"""Завдання 12.5. Принцип High Cohesion."""


class Stats:
    """Відповідає за статистичні обчислення."""

    def average(self, numbers):
        """Обчислює середнє значення."""
        if not numbers:
            raise ValueError("Список порожній")

        return sum(numbers) / len(numbers)

    def median(self, numbers):
        """Знаходить медіану."""
        if not numbers:
            raise ValueError("Список порожній")

        values = sorted(numbers)
        middle = len(values) // 2

        if len(values) % 2:
            return values[middle]

        return (values[middle - 1] + values[middle]) / 2


class TextTools:
    """Відповідає за обробку тексту."""

    def slugify(self, text):
        """Перетворює текст на URL-slug."""
        import re

        text = text.lower()
        text = re.sub(r"[^a-z0-9]+", "-", text)

        return text.strip("-")

    def word_count(self, text):
        """Підраховує кількість слів."""
        return len(text.split())


class Calendar:
    """Відповідає за календарні обчислення."""

    def is_leap_year(self, year):
        """Перевіряє високосний рік."""
        return year % 400 == 0 or (
            year % 4 == 0 and year % 100 != 0
        )

    def days_in_month(self, month, year):
        """Визначає кількість днів у місяці."""
        days = [
            31, 28, 31, 30, 31, 30,
            31, 31, 30, 31, 30, 31
        ]

        if not 1 <= month <= 12:
            raise ValueError("Неправильний місяць")

        if month == 2 and self.is_leap_year(year):
            return 29

        return days[month - 1]


if __name__ == "__main__":
    stats = Stats()
    tools = TextTools()
    calendar = Calendar()

    numbers = [2, 4, 6, 8, 10]

    print("=== Статистичні обчислення ===")
    print("Числа:", numbers)
    print("Середнє значення:", stats.average(numbers))
    print("Медіана:", stats.median(numbers))

    print("\n=== Обробка тексту ===")
    text = "Hello World Python"
    print("Текст:", text)
    print("Кількість слів:", tools.word_count(text))
    print("URL-slug:", tools.slugify(text))

    print("\n=== Календар ===")
    year = 2024
    month = 2

    print("Рік:", year)
    print("Високосний:", calendar.is_leap_year(year))
    print("Місяць:", month)
    print("Кількість днів:", calendar.days_in_month(month, year))

    print("\n=== Перевірка результатів ===")

    assert stats.average([2, 4, 6]) == 4
    assert stats.median([2, 4, 6]) == 4
    assert tools.word_count("Привіт світ") == 2
    assert calendar.days_in_month(2, 2024) == 29

    print("Усі перевірки пройдено успішно!")
