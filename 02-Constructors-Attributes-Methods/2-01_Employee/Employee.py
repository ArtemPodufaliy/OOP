
"""Клас для роботи з працівниками."""


class Employee:
    """Представляє працівника."""

    count = 0

    def __init__(self, name, salary=10000):
        """Ініціалізує працівника."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Некоректне ім'я")

        if isinstance(salary, bool) or not isinstance(salary, (int, float)):
            raise ValueError("Зарплата повинна бути числом")

        if salary < 0:
            raise ValueError("Зарплата не може бути від'ємною")

        self.name = name
        self.salary = salary
        Employee.count += 1

    def raise_salary(self, percent):
        """Збільшує зарплату на заданий відсоток."""
        if isinstance(percent, bool) or not isinstance(percent, (int, float)):
            raise ValueError("Відсоток повинен бути числом")

        if percent < 0:
            raise ValueError("Відсоток не може бути від'ємним")

        self.salary += self.salary * percent / 100
        return self.salary


if __name__ == "__main__":
    employee1 = Employee("Іван")
    employee2 = Employee("Петро", 15000)
    employee3 = Employee("Олег", 12000)

    employee1.raise_salary(10)

    print(employee1.name, employee1.salary)
    print(employee2.name, employee2.salary)
    print(employee3.name, employee3.salary)
    print("Кількість працівників:", Employee.count)

