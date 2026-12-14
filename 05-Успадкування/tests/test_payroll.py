from project.task_5_3.developer import Developer
from project.task_5_3.employee import Employee
from project.task_5_3.manager import Manager
from project.task_5_3.payroll import total_payroll


def test_manager_pay_has_bonus():
    assert Manager("A", 1000, 500).pay() == 1500


def test_developer_pay_depends_on_level():
    assert Developer("B", 1000, 2).pay() == 3000


def test_total_payroll():
    employees = [Employee("A", 100), Manager("B", 100, 50)]

    assert total_payroll(employees) == 250


def test_manager_is_employee():
    assert isinstance(Manager("A", 1, 1), Employee)
