
"""Тести для геометричних фігур."""

import unittest

from shapes import Shape, Circle, Rectangle, Triangle
from shapes import total_area, largest, sort_by_area


class TestShapes(unittest.TestCase):

    def test_circle_area(self):
        circle = Circle(2)
        self.assertAlmostEqual(circle.area(), 12.56637, places=4)

    def test_rectangle_area(self):
        rectangle = Rectangle(4, 5)
        self.assertEqual(rectangle.area(), 20)

    def test_triangle_area(self):
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.area(), 6)

    def test_total_area(self):
        figures = [Rectangle(2, 3), Rectangle(4, 5)]

        self.assertEqual(total_area(figures), 26)

    def test_largest(self):
        figures = [Circle(1), Rectangle(5, 5)]

        self.assertIsInstance(largest(figures), Rectangle)

    def test_sort_by_area(self):
        figures = [Rectangle(5, 5), Rectangle(2, 2)]

        result = sort_by_area(figures)

        self.assertEqual(result[0].area(), 4)
        self.assertEqual(result[1].area(), 25)

    def test_empty_list(self):
        self.assertIsNone(largest([]))
        self.assertEqual(total_area([]), 0)

    def test_invalid_triangle(self):
        with self.assertRaises(ValueError):
            Triangle(1, 2, 5)

    def test_inheritance(self):
        self.assertIsInstance(Circle(2), Shape)


if __name__ == "__main__":
    unittest.main()
