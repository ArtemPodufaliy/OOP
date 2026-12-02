
"""Тести для геометричних фігур."""

import unittest

from shape import Shape, Rectangle, Square


class TestShape(unittest.TestCase):

    def test_rectangle_area(self):
        rectangle = Rectangle(5, 3)
        self.assertEqual(rectangle.area(), 15)

    def test_square_area(self):
        square = Square(4)
        self.assertEqual(square.area(), 16)

    def test_square_sides(self):
        square = Square(5)

        self.assertEqual(square.width, 5)
        self.assertEqual(square.height, 5)

    def test_inheritance(self):
        square = Square(4)

        self.assertIsInstance(square, Square)
        self.assertIsInstance(square, Rectangle)
        self.assertIsInstance(square, Shape)

    def test_invalid_rectangle(self):
        with self.assertRaises(ValueError):
            Rectangle(0, 5)

    def test_invalid_square(self):
        with self.assertRaises(ValueError):
            Square(-3)


if __name__ == "__main__":
    unittest.main()
