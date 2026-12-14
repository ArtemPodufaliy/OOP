from project.task_11_9.employee import Employee
from project.task_11_9.payroll import Payroll
from project.task_11_9.payslip_formatter import PayslipFormatter
from project.task_11_9.repository import InMemoryEmployeeRepository
from project.task_11_9.salary_strategy import (
    DeveloperSalary,
    ManagerSalary,
    SalaryStrategy,
)


def test_salaries():
    assert Employee("A", 1000, DeveloperSalary()).salary() == 1000
    assert Employee("B", 1000, ManagerSalary()).salary() == 1200


def test_process_saves_and_formats():
    repository = InMemoryEmployeeRepository()
    employee = Employee("Ivan", 1000, DeveloperSalary())

    payslip = Payroll(repository, PayslipFormatter()).process(employee)

    assert payslip == "Ivan: 1000.00 UAH"
    assert repository.employees == [employee]


def test_new_position_needs_no_changes():
    class InternSalary(SalaryStrategy):
        def calculate(self, base: float) -> float:
            return base / 2

    assert Employee("C", 1000, InternSalary()).salary() == 500
