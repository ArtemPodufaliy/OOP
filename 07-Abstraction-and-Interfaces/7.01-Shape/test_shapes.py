
"""Тести для геометричних фігур."""
import unittest
from math import pi
from shapes import Shape, Rect, Circle


class TestShapes(unittest.TestCase):
    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Shape()

    def test_rectangle(self):
        shape = Rect(4, 3)
        self.assertEqual(shape.area(), 12)
        self.assertEqual(shape.perimeter(), 14)

    def test_circle(self):
        shape = Circle(2)
        self.assertAlmostEqual(shape.area(), 4 * pi)
        self.assertAlmostEqual(shape.perimeter(), 4 * pi)

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            Rect(0, 3)


if __name__ == "__main__":
    unittest.main()
