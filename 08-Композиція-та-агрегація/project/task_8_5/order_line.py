from dataclasses import dataclass

from project.task_8_5.product import Product


@dataclass(frozen=True)
class OrderLine:
    """Line owned by an order (composition)."""

    product: Product
    qty: int

    def total(self) -> float:
        return self.product.price * self.qty
