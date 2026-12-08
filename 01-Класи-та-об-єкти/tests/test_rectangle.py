import pytest

from project.rectangle import Rectangle


@pytest.mark.parametrize("width, height", [(0, 5), (5, -1)])
def test_incorrect_sides_raise_error(width, height):
    with pytest.raises(ValueError):
        Rectangle(width, height)


def test_area_and_perimeter():
    rectangle = Rectangle(3, 7)

    assert rectangle.area() == 21
    assert rectangle.perimeter() == 20


def test_is_square():
    assert Rectangle(4, 4).is_square()
    assert not Rectangle(4, 5).is_square()
