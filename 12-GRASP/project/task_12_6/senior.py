from project.task_12_6.ticket import Ticket


class Senior(Ticket):
    """Polymorphism: senior ticket costs 70 % of the price."""

    def price(self, base: float) -> float:
        """Return price of the ticket."""
        return base * 0.7
