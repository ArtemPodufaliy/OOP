
"""Тести для duck typing."""

import unittest

from chorus import Duck, Robot, Person, SilentObject, chorus


class TestChorus(unittest.TestCase):

    def test_duck_quote(self):
        self.assertEqual(Duck().quote(), "Кря-кря!")

    def test_robot_quote(self):
        self.assertEqual(Robot().quote(), "Система працює.")

    def test_person_quote(self):
        self.assertEqual(Person().quote(), "Привіт усім!")

    def test_chorus(self):
        objects = [Duck(), Robot(), Person()]

        self.assertEqual(
            len(chorus(objects)),
            3
        )

    def test_object_without_quote(self):
        objects = [Duck(), SilentObject()]

        self.assertEqual(chorus(objects), ["Кря-кря!"])

    def test_empty_list(self):
        self.assertEqual(chorus([]), [])


if __name__ == "__main__":
    unittest.main()
