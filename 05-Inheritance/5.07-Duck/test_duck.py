
"""Тести для множинного успадкування."""

import unittest

from duck import Movement, Flyer, Swimmer, Walker, Duck


class TestDuck(unittest.TestCase):

    def test_all_movements(self):
        duck = Duck()

        self.assertEqual(
            duck.move(),
            ["ходить", "плаває", "літає"]
        )

    def test_inheritance(self):
        duck = Duck()

        self.assertIsInstance(duck, Duck)
        self.assertIsInstance(duck, Flyer)
        self.assertIsInstance(duck, Swimmer)
        self.assertIsInstance(duck, Walker)
        self.assertIsInstance(duck, Movement)

    def test_mro(self):
        names = [cls.__name__ for cls in Duck.mro()]

        self.assertEqual(
            names,
            ["Duck", "Flyer", "Swimmer", "Walker", "Movement", "object"]
        )

    def test_empty_movement(self):
        movement = Movement()

        self.assertEqual(movement.move(), [])


if __name__ == "__main__":
    unittest.main()
