
"""Тести для міксинів."""

import unittest

from mixins import ReprMixin, EqMixin, Point, Book


class TestMixins(unittest.TestCase):

    def test_point_repr(self):
        point = Point(3, 5)

        self.assertEqual(repr(point), "Point(x=3, y=5)")

    def test_point_equal(self):
        a = Point(3, 5)
        b = Point(3, 5)

        self.assertEqual(a, b)

    def test_point_not_equal(self):
        self.assertNotEqual(Point(3, 5), Point(2, 5))

    def test_book_equal(self):
        a = Book("Кобзар", "Шевченко")
        b = Book("Кобзар", "Шевченко")

        self.assertEqual(a, b)

    def test_inheritance(self):
        point = Point(1, 2)

        self.assertIsInstance(point, ReprMixin)
        self.assertIsInstance(point, EqMixin)

    def test_invalid_book(self):
        with self.assertRaises(ValueError):
            Book("", "Шевченко")


if __name__ == "__main__":
    unittest.main()
