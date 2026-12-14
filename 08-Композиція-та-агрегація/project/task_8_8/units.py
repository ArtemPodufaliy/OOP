from project.task_8_8.attacker import Attacker
from project.task_8_8.entity import Entity
from project.task_8_8.health import Health
from project.task_8_8.mover import Mover


def create_orc() -> Entity:
    return Entity("Orc", [Health(100), Mover(5), Attacker(20)])


def create_tower() -> Entity:
    return Entity("Tower", [Health(300), Attacker(30)])


def create_rock() -> Entity:
    return Entity("Rock", [Health(500)])
