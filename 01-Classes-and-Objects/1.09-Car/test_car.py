
"""Тести до задачі 1.9."""
import unittest

from ch01_classes.car import Car


class TestCar(unittest.TestCase):
    """Тести класу Car."""

    def test_initial_fuel(self):
        """Перевірка початкового пального."""
        c = Car(50, 20, 10)
        self.assertEqual(c.fuel, 20)

    def test_refuel(self):
        """Заправка автомобіля."""
        c = Car(50, 20, 10)
        c.refuel(10)
        self.assertEqual(c.fuel, 30)

    def test_drive(self):
        """Витрата пального під час руху."""
        c = Car(50, 20, 10)
        c.drive(100)
        self.assertEqual(c.fuel, 10)

    def test_range_left(self):
        """Перевірка запасу ходу."""
        c = Car(50, 20, 10)
        self.assertEqual(c.range_left(), 200)


if __name__ == "__main__":
    unittest.main()
