from project.task_12_6.ticket import Ticket


class Child(Ticket):
    """Polymorphism: child ticket costs 50 % of the price."""

    def price(self, base: float) -> float:
        """Return price of the ticket."""
        return base * 0.5
