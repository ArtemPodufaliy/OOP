"""Тести до завдання 12.6."""

import unittest
from tickets import Adult, Child, Senior, Group, total


class TestTickets(unittest.TestCase):

    def test_adult_ticket(self):
        self.assertEqual(Adult().price(100), 100)

    def test_child_ticket(self):
        self.assertEqual(Child().price(100), 50)

    def test_group_ticket(self):
        self.assertEqual(Group(5).price(100), 90)

    def test_total(self):
        tickets = [Adult(), Child(), Senior()]
        self.assertEqual(total(tickets, 100), 220)


if __name__ == "__main__":
    unittest.main()
