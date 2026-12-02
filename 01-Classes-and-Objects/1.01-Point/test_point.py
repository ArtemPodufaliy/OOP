
"""Тести до задачі 1.1."""
import unittest

from ch01_classes.point import Point


class TestPoint(unittest.TestCase):
    """Тести класу Point."""

    def test_initial_coordinates(self):
        """Перевірка початкових координат."""
        p = Point(3, 4)
        self.assertEqual((p.x, p.y), (3, 4))

    def test_move(self):
        """Перевірка переміщення точки."""
        p = Point(2, 3)
        p.move(4, 5)
        self.assertEqual((p.x, p.y), (6, 8))

    def test_distance(self):
        """Відстань між точками."""
        a = Point(0, 0)
        b = Point(3, 4)
        self.assertEqual(a.distance_to(b), 5)

    def test_is_origin(self):
        """Перевірка початку координат."""
        p = Point(0, 0)
        self.assertTrue(p.is_origin())


if __name__ == "__main__":
    unittest.main()

