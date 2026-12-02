
"""Тести для класу Fraction."""

import unittest

from fraction import Fraction


class TestFraction(unittest.TestCase):

    def test_simplify(self):
        self.assertEqual(Fraction(2, 4), Fraction(1, 2))

    def test_add(self):
        self.assertEqual(
            Fraction(1, 2) + Fraction(1, 3),
            Fraction(5, 6)
        )

    def test_multiply(self):
        self.assertEqual(
            Fraction(2, 3) * Fraction(3, 4),
            Fraction(1, 2)
        )

    def test_comparison(self):
        self.assertTrue(Fraction(1, 2) < Fraction(3, 4))
        self.assertTrue(Fraction(3, 4) > Fraction(1, 2))

    def test_float(self):
        self.assertEqual(float(Fraction(1, 2)), 0.5)

    def test_zero_denominator(self):
        with self.assertRaises(ValueError):
            Fraction(1, 0)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            Fraction(1, 2) / Fraction(0, 1)


if __name__ == "__main__":
    unittest.main()
