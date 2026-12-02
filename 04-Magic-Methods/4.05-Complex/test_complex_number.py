
"""Тести для класу Complex."""

import unittest

from complex_number import Complex


class TestComplex(unittest.TestCase):

    def test_add(self):
        self.assertEqual(
            Complex(2, 3) + Complex(1, 2),
            Complex(3, 5)
        )

    def test_add_real_number(self):
        self.assertEqual(Complex(2, 3) + 2, Complex(4, 3))
        self.assertEqual(2 + Complex(2, 3), Complex(4, 3))

    def test_multiply(self):
        self.assertEqual(
            Complex(2, 3) * Complex(1, 2),
            Complex(-4, 7)
        )

    def test_absolute(self):
        self.assertEqual(abs(Complex(3, 4)), 5)

    def test_conjugate(self):
        self.assertEqual(Complex(2, 3).conjugate(), Complex(2, -3))

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            Complex("abc", 2)


if __name__ == "__main__":
    unittest.main()
