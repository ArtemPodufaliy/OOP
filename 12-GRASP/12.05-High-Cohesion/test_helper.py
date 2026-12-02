"""Тести до завдання 12.5."""

import unittest
from helper import Stats, TextTools, Calendar


class TestHelper(unittest.TestCase):

    def test_average(self):
        self.assertEqual(Stats().average([2, 4, 6]), 4)

    def test_slugify(self):
        self.assertEqual(TextTools().slugify("Hello World"), "hello-world")

    def test_leap_year(self):
        self.assertTrue(Calendar().is_leap_year(2024))


if __name__ == "__main__":
    unittest.main()
