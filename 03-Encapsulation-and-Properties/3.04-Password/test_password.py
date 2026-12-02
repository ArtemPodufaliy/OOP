
"""Тести до задачі 3.4."""

import unittest

from password import Password


class TestPassword(unittest.TestCase):
    """Тести класу Password."""

    def test_correct_password(self):
        password = Password("password123")
        self.assertTrue(password.check("password123"))

    def test_wrong_password(self):
        password = Password("password123")
        self.assertFalse(password.check("wrongpass"))

    def test_change_password(self):
        password = Password("password123")
        password.set("newpass123")

        self.assertTrue(password.check("newpass123"))
        self.assertFalse(password.check("password123"))

    def test_short_password(self):
        with self.assertRaises(ValueError):
            Password("12345")

    def test_empty_password(self):
        with self.assertRaises(ValueError):
            Password("")

    def test_password_is_hashed(self):
        password = Password("password123")
        self.assertNotEqual(password._hash, "password123")


if __name__ == "__main__":
    unittest.main()
