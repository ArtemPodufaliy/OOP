
import unittest

from task_10_4 import Fibonacci, Countdown


class TestFibonacci(unittest.TestCase):

    def test_fibonacci_numbers(self):
        result = list(Fibonacci(6))
        self.assertEqual(result, [0, 1, 1, 2, 3, 5])

    def test_empty_fibonacci(self):
        self.assertEqual(list(Fibonacci(0)), [])

    def test_one_number(self):
        self.assertEqual(list(Fibonacci(1)), [0])


class TestCountdown(unittest.TestCase):

    def test_countdown(self):
        self.assertEqual(list(Countdown(5)), [5, 4, 3, 2, 1])

    def test_zero_countdown(self):
        self.assertEqual(list(Countdown(0)), [])

    def test_one_countdown(self):
        self.assertEqual(list(Countdown(1)), [1])


if __name__ == "__main__":
    unittest.main()
