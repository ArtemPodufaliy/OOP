
"""Клас для створення квитків."""


class Ticket:
    """Представляє квиток з унікальним номером."""

    next_id = 1
    count = 0

    def __init__(self):
        """Створює квиток з унікальним ID."""
        self.id = Ticket.next_id

        Ticket.next_id += 1
        Ticket.count += 1

    @classmethod
    def created(cls):
        """Повертає кількість створених квитків."""
        return cls.count


if __name__ == "__main__":
    ticket1 = Ticket()
    ticket2 = Ticket()
    ticket3 = Ticket()

    print("Перший квиток:", ticket1.id)
    print("Другий квиток:", ticket2.id)
    print("Третій квиток:", ticket3.id)

    print("Створено квитків:", Ticket.created())

