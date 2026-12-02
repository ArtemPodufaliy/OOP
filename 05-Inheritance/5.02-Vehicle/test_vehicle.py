
"""Тести для транспортних засобів."""

import unittest

from vehicle import Vehicle, Car, Bike, Truck


class TestVehicle(unittest.TestCase):

    def test_car_wheels(self):
        car = Car("Toyota", 180)
        self.assertEqual(car.wheels(), 4)

    def test_bike_wheels(self):
        bike = Bike("Kawasaki", 160)
        self.assertEqual(bike.wheels(), 2)

    def test_truck(self):
        truck = Truck("Volvo", 100, 15)

        self.assertEqual(truck.wheels(), 6)
        self.assertEqual(truck.capacity, 15)

    def test_describe(self):
        car = Car("Toyota", 180)
        self.assertIn("Toyota", car.describe())
        self.assertIn("коліс: 4", car.describe())

    def test_inheritance(self):
        car = Car("Toyota", 180)

        self.assertIsInstance(car, Car)
        self.assertIsInstance(car, Vehicle)

    def test_invalid_speed(self):
        with self.assertRaises(ValueError):
            Car("Toyota", -10)

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            Truck("Volvo", 100, -5)


if __name__ == "__main__":
    unittest.main()
