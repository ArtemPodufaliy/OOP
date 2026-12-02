
"""Класи працівників та розрахунок зарплати."""


class Employee:
    """Базовий клас працівника."""

    def __init__(self, name, rate):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Потрібно вказати ім'я")

        if not isinstance(rate, (int, float)) or isinstance(rate, bool) or rate < 0:
            raise ValueError("Ставка не може бути від'ємною")

        self.name = name.strip()
        self.rate = rate

    def pay(self):
        return self.rate


class Manager(Employee):
    """Працівник із додатковим бонусом."""

    def __init__(self, name, rate, bonus):
        super().__init__(name, rate)

        if not isinstance(bonus, (int, float)) or isinstance(bonus, bool) or bonus < 0:
            raise ValueError("Бонус не може бути від'ємним")

        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


class Developer(Employee):
    """Розробник із надбавкою за рівень."""

    def __init__(self, name, rate, level_bonus):
        super().__init__(name, rate)

        if not isinstance(level_bonus, (int, float)) or isinstance(level_bonus, bool) or level_bonus < 0:
            raise ValueError("Надбавка не може бути від'ємною")

        self.level_bonus = level_bonus

    def pay(self):
        return super().pay() + self.level_bonus


def total_payroll(employees):
    """Повертає загальну суму зарплат."""
    return sum(employee.pay() for employee in employees)


if __name__ == "__main__":
    employees = [
        Employee("Іван", 15000),
        Manager("Олег", 20000, 5000),
        Developer("Петро", 18000, 3000)
    ]

    for employee in employees:
        print(employee.name, employee.pay())

    print("Загальна зарплата:", total_payroll(employees))

