from project.task_11_9.employee import Employee


class PayslipFormatter:
    """Creates text of a payslip."""

    def format(self, employee: Employee) -> str:
        return f"{employee.name}: {employee.salary():.2f} UAH"
