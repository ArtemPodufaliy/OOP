"""Тести до завдання 12.10."""

import unittest
from cinema import (
    Session,
    StandardPrice,
    VipPrice,
    BookingRepository,
    BookingController
)


class TestCinema(unittest.TestCase):

    def test_standard_booking(self):
        session = Session(["A1"], 100)
        repository = BookingRepository()
        controller = BookingController(repository)

        result = controller.book(session, "A1", StandardPrice())

        self.assertTrue(result["ok"])
        self.assertEqual(result["price"], 100)

    def test_vip_booking(self):
        session = Session(["A1"], 100)
        controller = BookingController(BookingRepository())

        result = controller.book(session, "A1", VipPrice())

        self.assertEqual(result["price"], 150)

    def test_occupied_seat(self):
        session = Session(["A1"], 100)
        controller = BookingController(BookingRepository())

        controller.book(session, "A1", StandardPrice())
        result = controller.book(session, "A1", StandardPrice())

        self.assertFalse(result["ok"])
        self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()
