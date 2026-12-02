
import unittest
from shapes import Rectangle, Square, stretch


class TestShapes(unittest.TestCase):

    def test_rectangle_area(self):
        rectangle = Rectangle(5, 4)
        self.assertEqual(rectangle.area(), 20)

    def test_square_area(self):
        square = Square(4)
        self.assertEqual(square.area(), 16)

    def test_stretch(self):
        rectangle = Rectangle(2, 3)
        result = stretch(rectangle)

        self.assertEqual(result.area(), 20)
        self.assertEqual(rectangle.area(), 6)

    def test_zero_size(self):
        rectangle = Rectangle(0, 5)
        self.assertEqual(rectangle.area(), 0)

    def test_negative_size(self):
        with self.assertRaises(ValueError):
            Square(-4)


if __name__ == "__main__":
    unittest.main()
