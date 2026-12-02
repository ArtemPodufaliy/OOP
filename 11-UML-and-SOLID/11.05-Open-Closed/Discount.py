
from abc import ABC, abstractmethod


class Discount(ABC):
    """Базовий клас знижки."""

    @abstractmethod
    def apply(self, amount):
        pass


class RegularDiscount(Discount):
    def apply(self, amount):
        return amount


class VipDiscount(Discount):
    def apply(self, amount):
        return amount * 0.8


class StudentDiscount(Discount):
    def apply(self, amount):
        return amount * 0.9


class EmployeeDiscount(Discount):
    # Новий тип знижки без зміни інших класів.
    def apply(self, amount):
        return amount * 0.7


def price(discount, amount):
    if amount < 0:
        raise ValueError("Ціна не може бути від'ємною")

    return discount.apply(amount)


if __name__ == "__main__":
    amount = 1000

    print("Звичайний клієнт:", price(RegularDiscount(), amount))
    print("VIP:", price(VipDiscount(), amount))
    print("Студент:", price(StudentDiscount(), amount))
    print("Працівник:", price(EmployeeDiscount(), amount))

