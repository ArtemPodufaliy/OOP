from project.task_8_8.attacker import Attacker
from project.task_8_8.entity import Entity
from project.task_8_8.health import Health


def attack(a: Entity, b: Entity) -> bool:
    """Attack b with a. Return False if it is impossible."""
    attacker = a.get(Attacker)
    health = b.get(Health)

    if attacker is None or health is None:
        return False

    health.take_damage(attacker.damage)

    return True
