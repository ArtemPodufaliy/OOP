from project.task_11_5.discount import Discount


class StudentDiscount(Discount):
    """Student."""

    @property
    def rate(self) -> float:
        return 0.1
