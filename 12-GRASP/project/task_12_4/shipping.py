class Shipping:
    """Low Coupling: depends only on the city_name() method."""

    CITY_COSTS = {"Київ": 50, "Львів": 70}
    DEFAULT_COST = 100

    def cost(self, customer) -> int:
        """Return shipping cost to the customer."""
        return self.CITY_COSTS.get(customer.city_name(), self.DEFAULT_COST)
