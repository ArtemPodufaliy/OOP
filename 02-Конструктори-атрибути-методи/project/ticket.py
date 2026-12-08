class Ticket:
    """Ticket with a unique increasing id."""

    _created = 0

    def __init__(self):
        """Create a ticket with the next id."""
        Ticket._created += 1
        self.id = Ticket._created

    @classmethod
    def created(cls) -> int:
        """Return number of created tickets."""
        return cls._created
