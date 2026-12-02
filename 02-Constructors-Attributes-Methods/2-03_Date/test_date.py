
"""Тести класу Date."""

import unittest

from date_model import Date


class TestDate(unittest.TestCase):
    """Перевірка роботи класу Date."""

    def test_create_date(self):
        value = Date(2024, 5, 10)
        self.assertEqual(value.year, 2024)
        self.assertEqual(value.month, 5)
        self.assertEqual(value.day, 10)

    def test_from_string(self):
        value = Date.from_string("2024-05-10")
        self.assertEqual(value.day, 10)

    def test_leap_year(self):
        self.assertTrue(Date.is_leap(2024))
        self.assertFalse(Date.is_leap(2023))

    def test_days_in_month(self):
        value = Date(2024, 2, 10)
        self.assertEqual(value.days_in_month(), 29)

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            Date(2024, 2, 30)

    def test_invalid_string(self):
        with self.assertRaises(ValueError):
            Date.from_string("10-05-2024")


if __name__ == "__main__":
    unittest.main()
