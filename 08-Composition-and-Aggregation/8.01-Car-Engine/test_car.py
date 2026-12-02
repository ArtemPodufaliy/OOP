
import unittest
from car import Car


class TestCar(unittest.TestCase):
    def test_drive_after_start(self):
        car = Car(120)
        car.start()
        car.drive(10)
        self.assertEqual(car.mileage, 10)

    def test_drive_when_stopped(self):
        with self.assertRaises(RuntimeError):
            Car(100).drive(5)

    def test_stop_engine(self):
        car = Car(100)
        car.start()
        car.stop()
        self.assertFalse(car.engine_running)

    def test_invalid_distance(self):
        car = Car(100)
        car.start()
        with self.assertRaises(ValueError):
            car.drive(-1)


if __name__ == "__main__":
    unittest.main()
