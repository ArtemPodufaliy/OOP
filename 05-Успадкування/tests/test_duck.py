from project.task_5_7.duck import Duck
from project.task_5_7.flyer import Flyer
from project.task_5_7.swimmer import Swimmer
from project.task_5_7.walker import Walker


def test_move_returns_all_ways():
    assert Duck().move() == ["fly", "swim", "walk"]


def test_mro_order():
    assert Duck.__mro__[1:4] == (Flyer, Swimmer, Walker)


def test_duck_is_every_parent():
    assert isinstance(Duck(), (Flyer, Swimmer, Walker))
    assert isinstance(Duck(), Swimmer)
