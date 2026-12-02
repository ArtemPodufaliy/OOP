
"""Тести для персонажів та бою."""

import unittest

from battle import Character, Warrior, Mage, Archer, battle


class TestBattle(unittest.TestCase):

    def test_warrior_attack(self):
        warrior = Warrior("Воїн", 30)

        self.assertEqual(warrior.attack(), 30)

    def test_mage_with_mana(self):
        mage = Mage("Маг", 50, 10, 2)

        self.assertEqual(mage.attack(), 50)
        self.assertEqual(mage.mana, 8)

    def test_mage_without_mana(self):
        mage = Mage("Маг", 50, 0, 2)

        self.assertEqual(mage.attack(), 10)

    def test_archer_hits(self):
        archer = Archer("Лучник", 25, lambda: 5)

        self.assertEqual(archer.attack(), 25)

    def test_archer_misses(self):
        archer = Archer("Лучник", 25, lambda: 2)

        self.assertEqual(archer.attack(), 0)

    def test_battle(self):
        team = [
            Warrior("Воїн", 30),
            Mage("Маг", 50, 10, 2)
        ]

        # У першому раунді команда завдає 80 шкоди,
        # у другому — 80, у третьому вистачає для перемоги
        self.assertEqual(battle(team, 150), 2)

    def test_zero_hp(self):
        team = [Warrior("Воїн", 30)]

        self.assertEqual(battle(team, 0), 0)

    def test_empty_team(self):
        with self.assertRaises(ValueError):
            battle([], 100)

    def test_invalid_dice(self):
        archer = Archer("Лучник", 25, lambda: 10)

        with self.assertRaises(ValueError):
            archer.attack()

    def test_inheritance(self):
        warrior = Warrior("Воїн", 30)

        self.assertIsInstance(warrior, Warrior)
        self.assertIsInstance(warrior, Character)


if __name__ == "__main__":
    unittest.main()
