from project.task_12_6.ticket import Ticket


class Adult(Ticket):
    """Polymorphism: adult ticket costs full price."""

    def price(self, base: float) -> float:
        """Return price of the ticket."""
        return base * 1
