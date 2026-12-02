
"""Тести для класів працівників."""

import unittest

from employee import Employee, Manager, Developer, total_payroll


class TestEmployee(unittest.TestCase):

    def test_employee_pay(self):
        employee = Employee("Іван", 15000)
        self.assertEqual(employee.pay(), 15000)

    def test_manager_pay(self):
        manager = Manager("Олег", 20000, 5000)
        self.assertEqual(manager.pay(), 25000)

    def test_developer_pay(self):
        developer = Developer("Петро", 18000, 3000)
        self.assertEqual(developer.pay(), 21000)

    def test_total_payroll(self):
        employees = [
            Employee("Іван", 15000),
            Manager("Олег", 20000, 5000),
            Developer("Петро", 18000, 3000)
        ]

        self.assertEqual(total_payroll(employees), 61000)

    def test_inheritance(self):
        manager = Manager("Олег", 20000, 5000)

        self.assertIsInstance(manager, Manager)
        self.assertIsInstance(manager, Employee)

    def test_invalid_rate(self):
        with self.assertRaises(ValueError):
            Employee("Іван", -100)


if __name__ == "__main__":
    unittest.main()
