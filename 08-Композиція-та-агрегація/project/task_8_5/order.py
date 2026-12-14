from project.task_8_5.order_line import OrderLine
from project.task_8_5.product import Product


class Order:
    """Order creates and owns its lines (composition)."""

    def __init__(self):
        self._lines: dict[Product, OrderLine] = {}

    def add(self, product: Product, qty: int):
        if qty <= 0:
            raise ValueError("Quantity must be positive.")

        if product in self._lines:
            qty += self._lines[product].qty

        self._lines[product] = OrderLine(product, qty)

    def total(self) -> float:
        return sum(line.total() for line in self._lines.values())

    def lines(self) -> tuple[OrderLine, ...]:
        return tuple(self._lines.values())
