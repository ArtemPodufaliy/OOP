
"""Тести до задачі 3.9."""

import unittest
import math

from circle import Circle


class TestCircle(unittest.TestCase):
    """Тести класу Circle."""

    def test_area(self):
        circle = Circle(5)
        self.assertAlmostEqual(circle.area, math.pi * 25)

    def test_radius(self):
        circle = Circle(3)
        self.assertEqual(circle.radius, 3)

    def test_area_cache(self):
        circle = Circle(5)

        first_area = circle.area
        second_area = circle.area

        self.assertEqual(first_area, second_area)
        self.assertEqual(circle.compute_count, 1)

    def test_recalculate_after_radius_change(self):
        circle = Circle(5)

        first_area = circle.area
        circle.radius = 10
        second_area = circle.area

        self.assertNotEqual(first_area, second_area)
        self.assertEqual(circle.compute_count, 2)

    def test_invalid_radius(self):
        with self.assertRaises(ValueError):
            Circle(-5)

    def test_zero_radius(self):
        with self.assertRaises(ValueError):
            Circle(0)


if __name__ == "__main__":
    unittest.main()
