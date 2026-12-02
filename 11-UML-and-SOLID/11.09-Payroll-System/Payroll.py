
from abc import ABC, abstractmethod


class Employee:
    """Інформація про працівника."""

    def __init__(self, name, hours=0, sales=0):
        self.name = name
        self.hours = hours
        self.sales = sales


class SalaryStrategy(ABC):
    """Базовий клас розрахунку зарплати."""

    @abstractmethod
    def calculate(self, employee):
        pass


class FixedSalary(SalaryStrategy):
    def __init__(self, amount):
        self.amount = amount

    def calculate(self, employee):
        return self.amount


class HourlySalary(SalaryStrategy):
    def __init__(self, rate):
        self.rate = rate

    def calculate(self, employee):
        return employee.hours * self.rate


class CommissionSalary(SalaryStrategy):
    def __init__(self, percent):
        self.percent = percent

    def calculate(self, employee):
        return employee.sales * self.percent / 100


class EmployeeRepository(ABC):
    @abstractmethod
    def save(self, employee, salary):
        pass


class PayslipFormatter(ABC):
    @abstractmethod
    def format(self, employee, salary):
        pass


class TextPayslipFormatter(PayslipFormatter):
    def format(self, employee, salary):
        return (
            f"Працівник: {employee.name}\n"
            f"Зарплата: {salary:.2f} грн"
        )


class Payroll:
    """Керує розрахунком і збереженням зарплати."""

    def __init__(self, strategy, repository, formatter):
        self.strategy = strategy
        self.repository = repository
        self.formatter = formatter

    def process(self, employee):
        salary = self.strategy.calculate(employee)

        self.repository.save(employee, salary)

        return self.formatter.format(employee, salary)


# Демонстрація роботи.
class MemoryRepository:
    def __init__(self):
        self.records = []

    def save(self, employee, salary):
        self.records.append((employee.name, salary))


if __name__ == "__main__":
    employee = Employee("Artem", hours=40)

    repository = MemoryRepository()

    payroll = Payroll(
        HourlySalary(150),
        repository,
        TextPayslipFormatter()
    )

    print(payroll.process(employee))
    print("Збережено:", repository.records)

