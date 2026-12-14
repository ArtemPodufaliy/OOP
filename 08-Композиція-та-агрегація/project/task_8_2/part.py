from project.task_8_2.part_info import PartInfo


class Part:
    """Part of a computer (composition)."""

    def __init__(self, info: PartInfo):
        if info.price < 0:
            raise ValueError("Price can't be negative.")

        self.name = info.name
        self.feature = info.feature
        self.price = info.price

    def spec(self) -> str:
        return f"{type(self).__name__}: {self.name}, {self.feature}"
