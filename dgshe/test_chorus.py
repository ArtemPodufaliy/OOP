from project.task_6_3.chorus import chorus
from project.task_6_3.duck import Duck
from project.task_6_3.person import Person
from project.task_6_3.robot import Robot


def test_collects_quotes():
    assert chorus([Duck(), Robot()]) == ["Quack!", "Beep-boop."]


def test_skips_objects_without_quote():
    assert chorus([1, Person(), "text"]) == ["Hello!"]


def test_empty_list():
    assert chorus([]) == []
