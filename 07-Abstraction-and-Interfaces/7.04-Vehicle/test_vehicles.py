
"""Тести для транспорту."""
import unittest
from vehicles import Vehicle, Car, Bicycle, Plane


class TestVehicles(unittest.TestCase):
    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Vehicle()

    def test_speeds(self):
        self.assertEqual(
            [Car().max_speed, Bicycle().max_speed, Plane().max_speed],
            [100, 20, 800]
        )

    def test_travel_time(self):
        self.assertEqual(Car().travel_time(200), 2)
        self.assertEqual(Bicycle().travel_time(0), 0)

    def test_invalid_distance(self):
        with self.assertRaises(ValueError):
            Plane().travel_time(-5)


if __name__ == "__main__":
    unittest.main()
