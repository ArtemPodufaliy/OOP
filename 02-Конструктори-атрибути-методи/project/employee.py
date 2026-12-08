class Employee:
    """Employee with a salary. Counts all created employees."""

    count = 0

    def __init__(self, name: str, salary: float = 10000):
        """Create an employee."""
        if salary < 0:
            raise ValueError("Salary can't be negative.")

        self.name = name
        self.salary = salary
        Employee.count += 1

    def raise_salary(self, percent: float):
        """Raise the salary by the given percentage."""
        if percent < 0:
            raise ValueError("Percent can't be negative.")

        self.salary += self.salary * percent / 100
