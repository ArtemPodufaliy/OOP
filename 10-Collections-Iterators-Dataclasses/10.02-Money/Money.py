from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Money:
    amount: Decimal
    currency: str = "UAH"

    def __post_init__(self):
        # Перетворюємо суму на Decimal
        self.amount = Decimal(str(self.amount))

        if self.amount < 0:
            raise ValueError("Сума не може бути від'ємною")

        if not self.currency:
            raise ValueError("Вкажіть валюту")

    def add(self, other):
        if self.currency != other.currency:
            raise ValueError("Валюти повинні збігатися")

        return Money(self.amount + other.amount, self.currency)

    def __str__(self):
        return f"{self.amount} {self.currency}"


if __name__ == "__main__":
    first = Money("150.50")
    second = Money("200.25")

    print("Перша сума:", first)
    print("Друга сума:", second)
    print("Разом:", first.add(second))
