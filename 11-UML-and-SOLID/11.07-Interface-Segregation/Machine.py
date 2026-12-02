
from abc import ABC, abstractmethod


class Printer(ABC):
    @abstractmethod
    def print(self, document):
        pass


class Scanner(ABC):
    @abstractmethod
    def scan(self):
        pass


class FaxSender(ABC):
    @abstractmethod
    def fax(self, document, number):
        pass


class OldPrinter(Printer):
    """Старий пристрій, який вміє тільки друкувати."""

    def print(self, document):
        return "Надруковано: " + document


class MultiFunction(Printer, Scanner, FaxSender):
    """Багатофункціональний пристрій."""

    def print(self, document):
        return "Надруковано: " + document

    def scan(self):
        return "Документ відскановано"

    def fax(self, document, number):
        return "Факс відправлено на " + number


def run_print_job(printer, document):
    # Функції потрібен тільки принтер.
    return printer.print(document)


if __name__ == "__main__":
    old = OldPrinter()
    multi = MultiFunction()

    print(run_print_job(old, "Звіт"))
    print(run_print_job(multi, "Документ"))
    print(multi.scan())
    print(multi.fax("Звіт", "123456"))

