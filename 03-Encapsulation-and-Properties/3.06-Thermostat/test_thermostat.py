
"""Тести до задачі 3.6."""

import unittest

from thermostat import Thermostat


class TestThermostat(unittest.TestCase):
    """Тести класу Thermostat."""

    def test_target_temperature(self):
        thermostat = Thermostat(10, 30, 22)
        self.assertEqual(thermostat.target, 22)

    def test_clamp_maximum(self):
        thermostat = Thermostat(10, 30, 22)
        thermostat.target = 40
        self.assertEqual(thermostat.target, 30)

    def test_clamp_minimum(self):
        thermostat = Thermostat(10, 30, 22)
        thermostat.target = 5
        self.assertEqual(thermostat.target, 10)

    def test_heating_needed(self):
        thermostat = Thermostat(10, 30, 22)
        self.assertTrue(thermostat.heating_needed(18))

    def test_heating_not_needed(self):
        thermostat = Thermostat(10, 30, 22)
        self.assertFalse(thermostat.heating_needed(25))

    def test_invalid_temperature(self):
        thermostat = Thermostat(10, 30, 22)

        with self.assertRaises(ValueError):
            thermostat.target = "тепло"

    def test_invalid_limits(self):
        with self.assertRaises(ValueError):
            Thermostat(30, 10, 20)


if __name__ == "__main__":
    unittest.main()
