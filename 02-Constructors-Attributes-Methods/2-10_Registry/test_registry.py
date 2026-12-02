
"""Тести класу Registry."""

import unittest

from registry import Registry


class TestRegistry(unittest.TestCase):
    """Перевірка роботи класу Registry."""

    def setUp(self):
        """Очищає реєстр перед кожним тестом."""
        Registry.clear()

    def test_add_object(self):
        Registry("Іван")
        self.assertEqual(len(Registry.all()), 1)

    def test_all_objects(self):
        Registry("Іван")
        Registry("Петро")

        self.assertEqual(len(Registry.all()), 2)

    def test_find_object(self):
        Registry("Іван")

        result = Registry.find("Іван")

        self.assertIsNotNone(result)
        self.assertEqual(result.name, "Іван")

    def test_find_missing(self):
        self.assertIsNone(Registry.find("Петро"))

    def test_clear(self):
        Registry("Іван")
        Registry("Петро")

        Registry.clear()

        self.assertEqual(len(Registry.all()), 0)

    def test_independent_list(self):
        Registry("Іван")

        result = Registry.all()
        result.clear()

        self.assertEqual(len(Registry.all()), 1)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            Registry("")


if __name__ == "__main__":
    unittest.main()
