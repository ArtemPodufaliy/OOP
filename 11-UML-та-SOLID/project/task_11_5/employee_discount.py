from project.task_11_5.discount import Discount


class EmployeeDiscount(Discount):
    """Employee of the shop."""

    @property
    def rate(self) -> float:
        return 0.3
