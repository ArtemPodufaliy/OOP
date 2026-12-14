from project.task_12_6.ticket import Ticket


class Group(Ticket):
    """Polymorphism: group ticket with a 10 % discount."""

    RATE = 0.9

    def __init__(self, size: int):
        """Create a ticket for several people."""
        if size <= 0:
            raise ValueError("Size must be positive.")

        self.size = size

    def price(self, base: float) -> float:
        """Return price for the whole group."""
        return base * self.size * self.RATE
