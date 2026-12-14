from project.task_12_1.product import Product


class OrderLine:
    """Information Expert: has product and qty, so counts subtotal."""

    def __init__(self, product: Product, qty: int):
        """Create a line."""
        if qty <= 0:
            raise ValueError("Quantity must be positive.")

        self._product = product
        self._qty = qty

    def subtotal(self) -> float:
        """Return price of the line."""
        return self._product.price * self._qty
