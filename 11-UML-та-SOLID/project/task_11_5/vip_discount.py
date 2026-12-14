from project.task_11_5.discount import Discount


class VipDiscount(Discount):
    """VIP customer."""

    @property
    def rate(self) -> float:
        return 0.2
