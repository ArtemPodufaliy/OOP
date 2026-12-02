
"""Тести класу Temperature."""

import unittest

from temperature import Temperature


class TestTemperature(unittest.TestCase):
    """Перевірка роботи класу Temperature."""

    def test_default_temperature(self):
        temp = Temperature()
        self.assertEqual(temp.celsius, 0)

    def test_from_fahrenheit(self):
        temp = Temperature.from_fahrenheit(32)
        self.assertAlmostEqual(temp.celsius, 0)

    def test_from_kelvin(self):
        temp = Temperature.from_kelvin(273.15)
        self.assertAlmostEqual(temp.celsius, 0)

    def test_to_fahrenheit(self):
        temp = Temperature(100)
        self.assertAlmostEqual(temp.to_fahrenheit(), 212)

    def test_is_valid(self):
        self.assertTrue(Temperature.is_valid(20))
        self.assertFalse(Temperature.is_valid(-300))

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            Temperature(-300)


if __name__ == "__main__":
    unittest.main()
