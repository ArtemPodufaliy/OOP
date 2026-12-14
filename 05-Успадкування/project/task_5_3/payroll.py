from project.task_5_3.employee import Employee


def total_payroll(employees: list[Employee]) -> float:
    return sum(employee.pay() for employee in employees)
