from project.task_8_4.employee import Employee


class Team:
    """Team consists of independent employees (aggregation)."""

    def __init__(self, name: str):
        self.name = name
        self._members: list[Employee] = []

    @property
    def members(self) -> tuple[Employee, ...]:
        return tuple(self._members)

    def add_member(self, employee: Employee):
        if employee in self._members:
            return

        self._members.append(employee)
        employee.join(self)

    def remove_member(self, employee: Employee):
        if employee not in self._members:
            return

        self._members.remove(employee)
        employee.leave(self)

    def total_salary(self) -> float:
        return sum(member.salary for member in self._members)
