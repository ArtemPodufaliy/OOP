
"""Тести до задачі 3.10."""

import unittest

from email_model import Email


class TestEmail(unittest.TestCase):
    """Тести класу Email."""

    def test_create_email(self):
        email = Email("ivan@gmail.com")
        self.assertEqual(email.address, "ivan@gmail.com")

    def test_user(self):
        email = Email("ivan@gmail.com")
        self.assertEqual(email.user, "ivan")

    def test_domain(self):
        email = Email("ivan@gmail.com")
        self.assertEqual(email.domain, "gmail.com")

    def test_change_email(self):
        email = Email("ivan@gmail.com")
        email.address = "ivan@outlook.com"

        self.assertEqual(email.address, "ivan@outlook.com")

    def test_without_at(self):
        with self.assertRaises(ValueError):
            Email("ivangmail.com")

    def test_two_at_symbols(self):
        with self.assertRaises(ValueError):
            Email("ivan@@gmail.com")

    def test_empty_user(self):
        with self.assertRaises(ValueError):
            Email("@gmail.com")

    def test_domain_without_dot(self):
        with self.assertRaises(ValueError):
            Email("ivan@gmailcom")

    def test_user_read_only(self):
        email = Email("ivan@gmail.com")

        with self.assertRaises(AttributeError):
            email.user = "petro"


if __name__ == "__main__":
    unittest.main()
