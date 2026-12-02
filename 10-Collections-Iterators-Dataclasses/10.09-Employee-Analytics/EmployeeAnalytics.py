
from dataclasses import dataclass


@dataclass
class Employee:
    """Інформація про працівника."""
    name: str
    department: str
    salary: float


def group_by_department(employees):
    """Групує працівників за відділами."""
    groups = {}

    for employee in employees:
        department = employee.department

        if department not in groups:
            groups[department] = []

        groups[department].append(employee)

    return groups


def average_salary(employees):
    """Обчислює середню зарплату працівників."""
    if not employees:
        return 0

    total = sum(employee.salary for employee in employees)
    return total / len(employees)

