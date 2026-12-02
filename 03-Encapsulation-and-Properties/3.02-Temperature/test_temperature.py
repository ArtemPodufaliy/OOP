
"""Тести до задачі 3.2."""

import unittest

from temperature import Temperature


class TestTemperature(unittest.TestCase):
    """Тести класу Temperature."""

    def test_celsius(self):
        temp = Temperature(25)
        self.assertEqual(temp.celsius, 25)

    def test_fahrenheit(self):
        temp = Temperature(0)
        self.assertEqual(temp.fahrenheit, 32)

    def test_set_fahrenheit(self):
        temp = Temperature()
        temp.fahrenheit = 212
        self.assertAlmostEqual(temp.celsius, 100)

    def test_absolute_zero(self):
        temp = Temperature(-273.15)
        self.assertEqual(temp.celsius, -273.15)

    def test_invalid_celsius(self):
        temp = Temperature()

        with self.assertRaises(ValueError):
            temp.celsius = -300

    def test_invalid_fahrenheit(self):
        temp = Temperature()

        with self.assertRaises(ValueError):
            temp.fahrenheit = "тепло"


if __name__ == "__main__":
    unittest.main()
