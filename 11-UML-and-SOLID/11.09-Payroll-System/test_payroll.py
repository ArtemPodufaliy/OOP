
import unittest

from payroll import (
    Employee,
    FixedSalary,
    HourlySalary,
    CommissionSalary,
    Payroll,
    TextPayslipFormatter
)


class FakeRepository:
    def __init__(self):
        self.records = []

    def save(self, employee, salary):
        self.records.append((employee.name, salary))


class TestPayroll(unittest.TestCase):

    def setUp(self):
        self.employee = Employee(
            "Artem",
            hours=40,
            sales=2000
        )

        self.repository = FakeRepository()
        self.formatter = TextPayslipFormatter()

    def test_fixed_salary(self):
        strategy = FixedSalary(15000)

        payroll = Payroll(
            strategy,
            self.repository,
            self.formatter
        )

        result = payroll.process(self.employee)

        self.assertIn("15000.00", result)
        self.assertEqual(self.repository.records[0][1], 15000)

    def test_hourly_salary(self):
        strategy = HourlySalary(150)

        self.assertEqual(
            strategy.calculate(self.employee),
            6000
        )

    def test_commission_salary(self):
        strategy = CommissionSalary(5)

        self.assertEqual(
            strategy.calculate(self.employee),
            100
        )

    def test_zero_hours(self):
        employee = Employee("Ivan", hours=0)

        self.assertEqual(
            HourlySalary(150).calculate(employee),
            0
        )

    def test_salary_saved(self):
        payroll = Payroll(
            FixedSalary(10000),
            self.repository,
            self.formatter
        )

        payroll.process(self.employee)

        self.assertEqual(len(self.repository.records), 1)


if __name__ == "__main__":
    unittest.main()
