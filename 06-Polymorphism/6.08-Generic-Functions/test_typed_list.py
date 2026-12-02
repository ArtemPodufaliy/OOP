
"""Тести для largest та TypedList."""

import unittest

from typed_list import largest, Product, TypedList


class TestTypedList(unittest.TestCase):

    def test_largest_numbers(self):
        self.assertEqual(largest([2, 8, 4, 10]), 10)

    def test_largest_strings(self):
        self.assertEqual(largest(["яблуко", "банан", "груша"]), "яблуко")

    def test_largest_products(self):
        products = [
            Product("Телефон", 12000),
            Product("Ноутбук", 25000),
            Product("Навушники", 3000)
        ]

        self.assertEqual(largest(products).name, "Ноутбук")

    def test_largest_with_key(self):
        words = ["кіт", "слон", "собака"]

        self.assertEqual(largest(words, key=len), "собака")

    def test_empty_list(self):
        self.assertIsNone(largest([]))

    def test_typed_list_append(self):
        numbers = TypedList(int, [1, 2])

        numbers.append(3)

        self.assertEqual(numbers, [1, 2, 3])

    def test_wrong_type(self):
        numbers = TypedList(int)

        with self.assertRaises(TypeError):
            numbers.append("текст")

    def test_wrong_initial_values(self):
        with self.assertRaises(TypeError):
            TypedList(int, [1, "два", 3])

    def test_product_comparison(self):
        a = Product("Телефон", 1000)
        b = Product("Ноутбук", 2000)

        self.assertTrue(a < b)


if __name__ == "__main__":
    unittest.main()
