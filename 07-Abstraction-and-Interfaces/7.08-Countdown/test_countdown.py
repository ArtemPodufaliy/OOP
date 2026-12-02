
"""Тести для Countdown."""
import unittest
from countdown import Countdown


class TestCountdown(unittest.TestCase):
    def test_iteration(self):
        self.assertEqual(list(Countdown(4)), [4, 3, 2, 1])

    def test_sequence_methods(self):
        values = Countdown(5)
        self.assertIn(3, values)
        self.assertEqual(values.index(2), 3)
        self.assertEqual(values.count(4), 1)

    def test_empty(self):
        self.assertEqual(list(Countdown(0)), [])

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            Countdown(-1)


if __name__ == "__main__":
    unittest.main()
