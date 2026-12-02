
"""Тести класу MathUtils."""

import unittest

from math_utils import MathUtils


class TestMathUtils(unittest.TestCase):
    """Перевірка математичних методів."""

    def test_gcd(self):
        self.assertEqual(MathUtils.gcd(24, 36), 12)

    def test_gcd_zero(self):
        self.assertEqual(MathUtils.gcd(0, 5), 5)

    def test_is_prime(self):
        self.assertTrue(MathUtils.is_prime(7))
        self.assertFalse(MathUtils.is_prime(8))

    def test_factorial(self):
        self.assertEqual(MathUtils.factorial(5), 120)

    def test_factorial_zero(self):
        self.assertEqual(MathUtils.factorial(0), 1)

    def test_factorial_negative(self):
        with self.assertRaises(ValueError):
            MathUtils.factorial(-1)

    def test_fibonacci(self):
        self.assertEqual(MathUtils.fibonacci(10), 55)

    def test_fibonacci_zero(self):
        self.assertEqual(MathUtils.fibonacci(0), 0)


if __name__ == "__main__":
    unittest.main()
