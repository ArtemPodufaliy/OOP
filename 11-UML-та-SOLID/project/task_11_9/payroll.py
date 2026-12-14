from project.task_11_9.employee import Employee
from project.task_11_9.payslip_formatter import PayslipFormatter
from project.task_11_9.repository import EmployeeRepository


class Payroll:
    """Saves an employee and creates a payslip."""

    def __init__(self, repository: EmployeeRepository,
                 formatter: PayslipFormatter):
        self._repository = repository
        self._formatter = formatter

    def process(self, employee: Employee) -> str:
        self._repository.save(employee)

        return self._formatter.format(employee)
