
"""Тести класу Employee."""

import unittest

from employee import Employee


class TestEmployee(unittest.TestCase):
    """Перевірка роботи класу Employee."""

    def setUp(self):
        """Скидає лічильник перед тестом."""
        Employee.count = 0

    def test_default_salary(self):
        employee = Employee("Іван")
        self.assertEqual(employee.salary, 10000)

    def test_custom_salary(self):
        employee = Employee("Петро", 15000)
        self.assertEqual(employee.salary, 15000)

    def test_raise_salary(self):
        employee = Employee("Олег", 10000)
        employee.raise_salary(10)
        self.assertEqual(employee.salary, 11000)

    def test_count(self):
        Employee("Іван")
        Employee("Петро")
        self.assertEqual(Employee.count, 2)

    def test_negative_salary(self):
        with self.assertRaises(ValueError):
            Employee("Іван", -100)


if __name__ == "__main__":
    unittest.main()

