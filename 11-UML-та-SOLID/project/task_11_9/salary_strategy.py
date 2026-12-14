from abc import ABC, abstractmethod


class SalaryStrategy(ABC):
    """Way to calculate a salary."""

    @abstractmethod
    def calculate(self, base: float) -> float:
        pass


class DeveloperSalary(SalaryStrategy):
    """Developer gets the base salary."""

    def calculate(self, base: float) -> float:
        return base


class ManagerSalary(SalaryStrategy):
    """Manager gets a 20 % bonus."""

    BONUS = 0.2

    def calculate(self, base: float) -> float:
        return base * (1 + self.BONUS)
