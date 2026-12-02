
"""Тести для класів тварин."""

import unittest

from animal import Animal, Dog, Cat, Cow


class TestAnimal(unittest.TestCase):

    def test_dog_speak(self):
        dog = Dog("Рекс")
        self.assertEqual(dog.speak(), "Гав-гав!")

    def test_cat_speak(self):
        cat = Cat("Мурчик")
        self.assertEqual(cat.speak(), "Няв!")

    def test_cow_speak(self):
        cow = Cow("Бурьонка")
        self.assertEqual(cow.speak(), "Му-у!")

    def test_intro(self):
        dog = Dog("Рекс")
        self.assertEqual(dog.intro(), "Мене звати Рекс. Гав-гав!")

    def test_inheritance(self):
        dog = Dog("Рекс")

        self.assertIsInstance(dog, Dog)
        self.assertIsInstance(dog, Animal)

    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Dog("")


if __name__ == "__main__":
    unittest.main()
