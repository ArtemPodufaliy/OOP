
"""Тести до задачі 3.3."""

import unittest

from person import Person


class TestPerson(unittest.TestCase):
    """Тести класу Person."""

    def test_create_person(self):
        person = Person("Іван", 20)
        self.assertEqual(person.name, "Іван")
        self.assertEqual(person.age, 20)

    def test_name_spaces(self):
        person = Person("  Олена  ", 25)
        self.assertEqual(person.name, "Олена")

    def test_change_age(self):
        person = Person("Петро", 17)
        person.age = 18
        self.assertTrue(person.is_adult)

    def test_is_not_adult(self):
        person = Person("Іван", 16)
        self.assertFalse(person.is_adult)

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Person("   ", 20)

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            Person("Олена", 160)

    def test_negative_age(self):
        with self.assertRaises(ValueError):
            Person("Петро", -1)


if __name__ == "__main__":
    unittest.main()
