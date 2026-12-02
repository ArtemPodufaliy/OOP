
"""Тести до задачі 1.2."""
import unittest

from ch01_classes.rectangle import Rectangle


class TestRectangle(unittest.TestCase):
    """Тести класу Rectangle."""

    def test_area(self):
        """Перевірка площі прямокутника."""
        r = Rectangle(4, 5)
        self.assertEqual(r.area(), 20)

    def test_perimeter(self):
        """Перевірка периметра."""
        r = Rectangle(4, 5)
        self.assertEqual(r.perimeter(), 18)

    def test_is_square(self):
        """Перевірка квадрата."""
        r = Rectangle(5, 5)
        self.assertTrue(r.is_square())

    def test_not_square(self):
        """Перевірка звичайного прямокутника."""
        r = Rectangle(4, 6)
        self.assertFalse(r.is_square())


if __name__ == "__main__":
    unittest.main()
