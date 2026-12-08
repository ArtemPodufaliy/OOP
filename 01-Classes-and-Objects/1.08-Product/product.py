class Product:
    """Product with a price and a discount in percents."""

    def __init__(self, name: str, price: float, discount: int = 0):
        if price < 0:
            raise ValueError("Price can't be negative.")

        self.name = name
        self.price = price
        self.set_discount(discount)

    def set_discount(self, percent: int):
        if percent < 0 or percent > 100:
            raise ValueError("Discount must be between 0 and 100.")

        self.discount = percent

    def final_price(self) -> float:
        return self.price * (1 - self.discount / 100)

    def total(self, quantity: int) -> float:
        if quantity < 0:
            raise ValueError("Quantity can't be negative.")

        return self.final_price() * quantity
