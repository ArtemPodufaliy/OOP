
"""Тести до задачі 1.7."""
import unittest

from ch01_classes.stack import Stack


class TestStack(unittest.TestCase):
    """Тести класу Stack."""

    def test_initially_empty(self):
        """Стек спочатку порожній."""
        s = Stack()
        self.assertTrue(s.is_empty())
        self.assertEqual(s.size(), 0)

    def test_push(self):
        """Додавання елементів."""
        s = Stack()
        s.push(10)
        s.push(20)
        self.assertEqual(s.size(), 2)

    def test_pop(self):
        """Видалення останнього елемента."""
        s = Stack()
        s.push(10)
        s.push(20)
        self.assertEqual(s.pop(), 20)
        self.assertEqual(s.size(), 1)

    def test_peek(self):
        """Перегляд верхнього елемента."""
        s = Stack()
        s.push(5)
        s.push(15)
        self.assertEqual(s.peek(), 15)
        self.assertEqual(s.size(), 2)


if __name__ == "__main__":
    unittest.main()
