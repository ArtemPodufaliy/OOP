from project.task_11_5.discount import Discount


def price(discount: Discount, amount: float) -> float:
    return discount.apply(amount)
