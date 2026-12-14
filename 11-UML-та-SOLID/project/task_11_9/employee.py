from dataclasses import dataclass

from project.task_11_9.salary_strategy import SalaryStrategy


@dataclass(frozen=True)
class Employee:
    """Data of an employee."""

    name: str
    base_salary: float
    strategy: SalaryStrategy

    def salary(self) -> float:
        return self.strategy.calculate(self.base_salary)
