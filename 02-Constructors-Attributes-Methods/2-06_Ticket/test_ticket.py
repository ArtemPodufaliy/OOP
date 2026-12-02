
"""Тести класу Ticket."""

import unittest

from ticket import Ticket


class TestTicket(unittest.TestCase):
    """Перевірка роботи класу Ticket."""

    def setUp(self):
        """Скидає лічильники перед кожним тестом."""
        Ticket.next_id = 1
        Ticket.count = 0

    def test_first_id(self):
        ticket = Ticket()
        self.assertEqual(ticket.id, 1)

    def test_unique_ids(self):
        ticket1 = Ticket()
        ticket2 = Ticket()

        self.assertNotEqual(ticket1.id, ticket2.id)
        self.assertEqual(ticket2.id, 2)

    def test_created_count(self):
        Ticket()
        Ticket()
        Ticket()

        self.assertEqual(Ticket.created(), 3)

    def test_empty_count(self):
        self.assertEqual(Ticket.created(), 0)


if __name__ == "__main__":
    unittest.main()
