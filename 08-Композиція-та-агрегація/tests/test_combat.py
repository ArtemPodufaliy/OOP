from project.task_8_8.combat import attack
from project.task_8_8.health import Health
from project.task_8_8.units import create_orc, create_rock, create_tower


def test_orc_damages_tower():
    tower = create_tower()

    assert attack(create_orc(), tower)
    assert tower.get(Health).points == 280


def test_rock_cannot_attack():
    orc = create_orc()

    assert not attack(create_rock(), orc)
    assert orc.get(Health).points == 100


def test_health_does_not_go_below_zero():
    orc = create_orc()

    for _ in range(10):
        attack(create_tower(), orc)

    assert orc.get(Health).points == 0
