
"""Тести класу Person."""

import unittest

from person import Person


class TestPerson(unittest.TestCase):
    """Перевірка роботи класу Person."""

    def test_create_person(self):
        person = Person("Іван", "Коваль")
        self.assertEqual(person.first_name, "Іван")
        self.assertEqual(person.last_name, "Коваль")

    def test_from_full_name(self):
        person = Person.from_full_name("Іван Коваль")
        self.assertEqual(person.full_name(), "Іван Коваль")

    def test_full_name(self):
        person = Person("Петро", "Шевченко")
        self.assertEqual(person.full_name(), "Петро Шевченко")

    def test_initials(self):
        person = Person("Іван", "Коваль")
        self.assertEqual(person.initials(), "І.К.")

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Person.from_full_name("Іван")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            Person("", "Коваль")


if __name__ == "__main__":
    unittest.main()
