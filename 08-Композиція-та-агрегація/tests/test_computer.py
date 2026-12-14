import pytest

from project.task_8_2.computer import Computer
from project.task_8_2.part_info import PartInfo


@pytest.fixture
def computer():
    return Computer(PartInfo("Ryzen 5", "6 cores", 5000),
                    PartInfo("Kingston", "16 GB", 2000),
                    PartInfo("Samsung", "1 TB", 3000))


def test_total_price(computer):
    assert computer.total_price() == 10000


def test_spec(computer):
    assert computer.spec().startswith("CPU: Ryzen 5, 6 cores\n")


def test_negative_price_fails():
    part = PartInfo("Part", "feature", -1)

    with pytest.raises(ValueError):
        Computer(part, part, part)
