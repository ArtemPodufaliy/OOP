
import unittest

from task_10_9 import (
    Employee,
    group_by_department,
    average_salary
)


class TestEmployees(unittest.TestCase):

    def setUp(self):
        self.employees = [
            Employee("Іван", "IT", 30000),
            Employee("Олег", "IT", 40000),
            Employee("Петро", "Продажі", 25000)
        ]

    def test_group_by_department(self):
        groups = group_by_department(self.employees)

        self.assertEqual(len(groups["IT"]), 2)
        self.assertEqual(len(groups["Продажі"]), 1)

    def test_average_salary(self):
        result = average_salary(self.employees)

        self.assertEqual(result, 95000 / 3)

    def test_empty_employees(self):
        self.assertEqual(average_salary([]), 0)

    def test_one_employee(self):
        employee = Employee("Андрій", "IT", 20000)

        self.assertEqual(average_salary([employee]), 20000)


if __name__ == "__main__":
    unittest.main()
