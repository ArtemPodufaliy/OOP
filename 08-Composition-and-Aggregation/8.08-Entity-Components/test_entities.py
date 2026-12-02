
import unittest
from entities import Health, Attacker, Orc, Tower, Rock, attack


class TestEntities(unittest.TestCase):
    def test_orc_has_all_components(self):
        orc = Orc()

        self.assertTrue(orc.has(Health))
        self.assertTrue(orc.has(Attacker))

    def test_attack_reduces_health(self):
        orc = Orc()
        tower = Tower()

        attack(orc, tower)

        self.assertEqual(tower.get(Health).hp, 180)

    def test_rock_cannot_attack(self):
        with self.assertRaises(TypeError):
            attack(Rock(), Orc())

    def test_entity_without_health_cannot_be_target(self):
        empty = type("Empty", (), {})()

        with self.assertRaises(TypeError):
            attack(Orc(), empty)


if __name__ == "__main__":
    unittest.main()
