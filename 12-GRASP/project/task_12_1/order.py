from project.task_12_1.order_line import OrderLine
from project.task_12_1.product import Product


class Order:
    """Information Expert: has all lines, so counts the total."""

    def __init__(self, discount_pct: float = 0):
        """Create an order with a discount in percents."""
        if not 0 <= discount_pct <= 100:
            raise ValueError("Discount must be between 0 and 100.")

        self._discount_pct = discount_pct
        self._lines: list[OrderLine] = []

    def add(self, product: Product, qty: int):
        """Add a product to the order."""
        self._lines.append(OrderLine(product, qty))

    def total(self) -> float:
        """Return price of the order with the discount."""
        full_price = sum(line.subtotal() for line in self._lines)

        return full_price * (1 - self._discount_pct / 100)
