
"""Тести для singledispatch та Calculator."""

import unittest

from calculator import describe, Calculator


class TestCalculator(unittest.TestCase):

    def test_integer(self):
        self.assertEqual(describe(10), "Ціле число: 10")

    def test_float(self):
        self.assertEqual(describe(2.5), "Дробове число: 2.5")

    def test_string(self):
        self.assertEqual(describe("Привіт"), "Рядок: Привіт")

    def test_list(self):
        self.assertEqual(describe([1, 2, 3]), "Список із 3 елементів")

    def test_dictionary(self):
        self.assertEqual(describe({"a": 1}), "Словник із 1 записів")

    def test_default(self):
        self.assertEqual(describe(None), "Невідомий тип: None")

    def test_add_numbers(self):
        self.assertEqual(Calculator().add(2, 3, 4), 9)

    def test_add_strings(self):
        self.assertEqual(Calculator().add("Добрий ", "день"), "Добрий день")

    def test_empty_add(self):
        self.assertEqual(Calculator().add(), 0)

    def test_mixed_values(self):
        with self.assertRaises(TypeError):
            Calculator().add(2, "три")


if __name__ == "__main__":
    unittest.main()
