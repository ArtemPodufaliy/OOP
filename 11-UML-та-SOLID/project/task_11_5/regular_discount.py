from project.task_11_5.discount import Discount


class RegularDiscount(Discount):
    """Regular customer."""

    @property
    def rate(self) -> float:
        return 0
