
"""Працівники та команди з двостороннім зв'язком."""


class Employee:
    """Працівник може входити до кількох команд (агрегація)."""

    def __init__(self, name, salary):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я не може бути порожнім")
        if not isinstance(salary, (int, float)) or isinstance(salary, bool) or salary < 0:
            raise ValueError("Зарплата має бути невід'ємною")

        self.name = name
        self.salary = salary
        self._teams = set()

    @property
    def teams(self):
        return frozenset(self._teams)


class Team:
    """Команда об'єднує незалежних працівників (агрегація)."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва команди не може бути порожньою")

        self.name = name
        self._members = set()

    @property
    def members(self):
        return frozenset(self._members)

    def add_member(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("Потрібен Employee")

        self._members.add(employee)
        employee._teams.add(self)

    def remove_member(self, employee):
        if employee not in self._members:
            raise ValueError("Працівник не входить до команди")

        self._members.remove(employee)
        employee._teams.remove(self)

    def total_salary(self):
        return sum(member.salary for member in self._members)


if __name__ == "__main__":
    anna = Employee("Анна", 20000)
    dev = Team("Розробка")
    support = Team("Підтримка")

    dev.add_member(anna)
    support.add_member(anna)

    print(dev.total_salary(), len(anna.teams))

