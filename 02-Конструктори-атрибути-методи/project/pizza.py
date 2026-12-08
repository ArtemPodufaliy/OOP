class Pizza:
    """Pizza with a size and toppings."""

    PRICE_PER_CM = 5
    TOPPING_PRICE = 10

    def __init__(self, size: int = 30, toppings: list[str] | None = None):
        """Create a pizza with its own list of toppings."""
        if size <= 0:
            raise ValueError("Size must be positive.")

        self.size = size
        self.toppings = list(toppings or [])

    def add(self, topping: str) -> "Pizza":
        """Add a topping and return the same pizza."""
        self.toppings.append(topping)

        return self

    def price(self) -> int:
        """Return price of the size plus price of toppings."""
        base_price = self.size * self.PRICE_PER_CM

        return base_price + len(self.toppings) * self.TOPPING_PRICE
