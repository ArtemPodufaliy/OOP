
"""Тести для класу Time."""

import unittest

from time_model import Time


class TestTime(unittest.TestCase):

    def test_normalization(self):
        self.assertEqual(str(Time(1, 70, 80)), "02:11:20")

    def test_add(self):
        self.assertEqual(
            str(Time(1, 30, 0) + Time(0, 45, 0)),
            "02:15:00"
        )

    def test_subtract(self):
        self.assertEqual(
            str(Time(2, 0, 0) - Time(1, 30, 0)),
            "00:30:00"
        )

    def test_negative_result(self):
        with self.assertRaises(ValueError):
            Time(1, 0, 0) - Time(2, 0, 0)

    def test_invalid_time(self):
        with self.assertRaises(ValueError):
            Time(-1, 0, 0)

    def test_hash(self):
        self.assertEqual(hash(Time(1, 0, 0)), hash(Time(0, 60, 0)))


if __name__ == "__main__":
    unittest.main()
