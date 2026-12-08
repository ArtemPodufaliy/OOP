import pytest

from project.car import Car


def test_refuel_does_not_overfill_tank():
    car = Car("Skoda", 50, 10)

    car.refuel(100)

    assert car.fuel == 50


def test_drive_is_limited_by_fuel():
    car = Car("Skoda", 50, 10)
    car.refuel(10)

    assert car.drive(500) == 100
    assert car.range_left() == 0


def test_negative_distance_raises_error():
    with pytest.raises(ValueError):
        Car("Skoda", 50, 10).drive(-5)
