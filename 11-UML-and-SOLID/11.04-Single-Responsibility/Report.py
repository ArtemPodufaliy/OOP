
from abc import ABC, abstractmethod


class ReportData:
    """Зберігає числа та рахує статистику."""

    def __init__(self, values):
        self.values = values

    def total(self):
        return sum(self.values)

    def average(self):
        if not self.values:
            return 0
        return self.total() / len(self.values)


class TextFormatter:
    """Форматує звіт звичайним текстом."""

    def format(self, data):
        return (
            f"Сума: {data.total()}\n"
            f"Середнє: {data.average()}"
        )


class CsvFormatter:
    """Форматує звіт у CSV."""

    def format(self, data):
        return (
            "sum,average\n"
            f"{data.total()},{data.average()}"
        )


class Saver(ABC):
    """Базовий клас для збереження."""

    @abstractmethod
    def save(self, content):
        pass


class FileSaver(Saver):
    def __init__(self, filename):
        self.filename = filename

    def save(self, content):
        with open(self.filename, "w", encoding="utf-8") as file:
            file.write(content)


class Report:
    """Керує формуванням і збереженням звіту."""

    def __init__(self, formatter, saver):
        self.formatter = formatter
        self.saver = saver

    def create(self, data):
        content = self.formatter.format(data)
        self.saver.save(content)
        return content


# Демонстрація роботи
if __name__ == "__main__":
    data = ReportData([10, 20, 30])
    report = Report(TextFormatter(), FileSaver("report.txt"))

    result = report.create(data)
    print(result)

