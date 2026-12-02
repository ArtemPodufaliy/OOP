
"""Тести до задачі 1.3."""
import unittest

from ch01_classes.counter import Counter


class TestCounter(unittest.TestCase):
    """Тести класу Counter."""

    def test_initial_value(self):
        """Початкове значення лічильника."""
        c = Counter()
        self.assertEqual(c.value(), 0)

    def test_increment(self):
        """Збільшення лічильника."""
        c = Counter()
        c.increment()
        c.increment()
        self.assertEqual(c.value(), 2)

    def test_decrement(self):
        """Зменшення лічильника."""
        c = Counter(5)
        c.decrement()
        self.assertEqual(c.value(), 4)

    def test_reset(self):
        """Скидання лічильника."""
        c = Counter(10)
        c.reset()
        self.assertEqual(c.value(), 0)


if __name__ == "__main__":
    unittest.main()
