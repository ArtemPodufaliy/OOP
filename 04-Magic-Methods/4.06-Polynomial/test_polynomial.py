
"""Тести для класу Polynomial."""

import unittest

from polynomial import Polynomial


class TestPolynomial(unittest.TestCase):

    def test_add(self):
        a = Polynomial([1, 0, 2])
        b = Polynomial([2, 1])

        self.assertEqual(str(a + b), "3 + x + 2x^2")

    def test_multiply(self):
        a = Polynomial([1, 1])
        b = Polynomial([1, 1])

        self.assertEqual(str(a * b), "1 + 2x + x^2")

    def test_call(self):
        a = Polynomial([1, 0, 2])

        self.assertEqual(a(2), 9)

    def test_degree(self):
        self.assertEqual(Polynomial([1, 0, 2]).degree, 2)

    def test_zero_polynomial(self):
        self.assertEqual(str(Polynomial([0, 0, 0])), "0")

    def test_invalid_coefficients(self):
        with self.assertRaises(ValueError):
            Polynomial([1, "abc", 2])


if __name__ == "__main__":
    unittest.main()
