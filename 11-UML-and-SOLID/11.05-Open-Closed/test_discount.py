
import unittest

from discount import (
    price,
    RegularDiscount,
    VipDiscount,
    StudentDiscount,
    EmployeeDiscount
)


class TestDiscount(unittest.TestCase):

    def test_regular_discount(self):
        self.assertEqual(price(RegularDiscount(), 1000), 1000)

    def test_vip_discount(self):
        self.assertEqual(price(VipDiscount(), 1000), 800)

    def test_student_discount(self):
        self.assertEqual(price(StudentDiscount(), 1000), 900)

    def test_employee_discount(self):
        self.assertEqual(price(EmployeeDiscount(), 1000), 700)

    def test_zero_price(self):
        self.assertEqual(price(VipDiscount(), 0), 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            price(RegularDiscount(), -100)


if __name__ == "__main__":
    unittest.main()
