import pytest

from project.task_5_1.animal import Animal
from project.task_5_1.cat import Cat
from project.task_5_1.cow import Cow
from project.task_5_1.dog import Dog


@pytest.mark.parametrize("cls, sound", [
    (Dog, "Woof!"), (Cat, "Meow!"), (Cow, "Moo!"),
])
def test_speak(cls, sound):
    assert cls("Bob").speak() == sound


def test_intro_uses_child_speak():
    assert Dog("Rex").intro() == "I am Rex. Woof!"


def test_dog_is_animal():
    assert isinstance(Dog("Rex"), Animal)


def test_base_speak_is_not_implemented():
    with pytest.raises(NotImplementedError):
        Animal("Bob").speak()
