from abc import ABC, abstractmethod

from project.task_11_9.employee import Employee


class EmployeeRepository(ABC):
    """Storage of employees."""

    @abstractmethod
    def save(self, employee: Employee):
        pass


class InMemoryEmployeeRepository(EmployeeRepository):
    """Keeps employees in memory."""

    def __init__(self):
        self.employees: list[Employee] = []

    def save(self, employee: Employee):
        self.employees.append(employee)
