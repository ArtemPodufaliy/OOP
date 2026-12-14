import pytest

from project.task_8_1.car import Car


def test_cannot_drive_with_engine_off():
    with pytest.raises(RuntimeError):
        Car(100).drive(10)


def test_drive_adds_mileage():
    car = Car(100)
    car.start()

    car.drive(10)
    car.drive(5)

    assert car.mileage == 15


def test_stop_turns_engine_off():
    car = Car(100)
    car.start()

    car.stop()

    assert not car.is_running
