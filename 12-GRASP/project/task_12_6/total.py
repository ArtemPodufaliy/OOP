from project.task_12_6.ticket import Ticket


def total(tickets: list[Ticket], base: float) -> float:
    """Return price of all tickets."""
    return sum(ticket.price(base) for ticket in tickets)
