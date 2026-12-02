
"""Тести для класу Vector."""

import unittest

from vector import Vector


class TestVector(unittest.TestCase):

    def test_add(self):
        a = Vector(2, 3)
        b = Vector(4, 1)

        self.assertEqual(a + b, Vector(6, 4))

    def test_multiply(self):
        a = Vector(2, 3)

        self.assertEqual(a * 2, Vector(4, 6))
        self.assertEqual(2 * a, Vector(4, 6))

    def test_negative(self):
        self.assertEqual(-Vector(2, 3), Vector(-2, -3))

    def test_dot(self):
        self.assertEqual(Vector(2, 3).dot(Vector(4, 1)), 11)

    def test_invalid_coordinates(self):
        with self.assertRaises(ValueError):
            Vector("abc", 3)

    def test_operands_are_not_changed(self):
        a = Vector(2, 3)
        b = Vector(1, 1)

        result = a + b

        self.assertEqual(a, Vector(2, 3))
        self.assertEqual(b, Vector(1, 1))
        self.assertIsNot(result, a)


if __name__ == "__main__":
    unittest.main()
