
"""Тести для класу Bag."""

import unittest

from bag import Bag


class TestBag(unittest.TestCase):

    def test_get_item(self):
        bag = Bag({"a": 3, "b": 2})

        self.assertEqual(bag["a"], 3)
        self.assertEqual(bag["c"], 0)

    def test_set_item(self):
        bag = Bag({"a": 2})

        bag["b"] = 3
        self.assertEqual(bag["b"], 3)

        bag["a"] = 0
        self.assertEqual(bag["a"], 0)

    def test_length(self):
        bag = Bag({"a": 3, "b": 2})

        self.assertEqual(len(bag), 5)

    def test_contains(self):
        bag = Bag({"a": 2})

        self.assertIn("a", bag)
        self.assertNotIn("b", bag)

    def test_add(self):
        a = Bag({"a": 2, "b": 1})
        b = Bag({"a": 1, "c": 2})

        self.assertEqual(a + b, Bag({"a": 3, "b": 1, "c": 2}))

    def test_iteration(self):
        bag = Bag({"a": 2, "b": 1})

        self.assertEqual(list(bag), ["a", "a", "b"])

    def test_invalid_count(self):
        with self.assertRaises(ValueError):
            Bag({"a": -1})


if __name__ == "__main__":
    unittest.main()
