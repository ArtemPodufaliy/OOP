from project.task_8_2.cpu import CPU
from project.task_8_2.disk import Disk
from project.task_8_2.part_info import PartInfo
from project.task_8_2.ram import RAM


class Computer:
    """Computer creates and owns its parts (composition)."""

    def __init__(self, cpu: PartInfo, ram: PartInfo, disk: PartInfo):
        self._parts = (CPU(cpu), RAM(ram), Disk(disk))

    def total_price(self) -> float:
        return sum(part.price for part in self._parts)

    def spec(self) -> str:
        return "\n".join(part.spec() for part in self._parts)
