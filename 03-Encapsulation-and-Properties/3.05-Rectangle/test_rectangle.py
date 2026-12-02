
"""Тести до задачі 3.5."""

import unittest

from rectangle import Rectangle


class TestRectangle(unittest.TestCase):
    """Тести класу Rectangle."""

    def test_area(self):
        rectangle = Rectangle(5, 10)
        self.assertEqual(rectangle.area, 50)

    def test_perimeter(self):
        rectangle = Rectangle(5, 10)
        self.assertEqual(rectangle.perimeter, 30)

    def test_change_width(self):
        rectangle = Rectangle(5, 10)
        rectangle.width = 8
        self.assertEqual(rectangle.area, 80)

    def test_zero_width(self):
        with self.assertRaises(ValueError):
            Rectangle(0, 10)

    def test_negative_height(self):
        with self.assertRaises(ValueError):
            Rectangle(5, -2)

    def test_invalid_width(self):
        rectangle = Rectangle(5, 10)

        with self.assertRaises(ValueError):
            rectangle.width = "велика"


if __name__ == "__main__":
    unittest.main()
