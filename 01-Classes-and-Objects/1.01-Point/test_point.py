from project.point import Point


def test_distance_to_returns_correct_value():
    # Arrange
    first = Point(0, 0)
    second = Point(3, 4)

    # Act
    distance = first.distance_to(second)

    # Assert
    assert distance == 5


def test_move_changes_coordinates():
    point = Point(1, 1)

    point.move(2, -3)

    assert (point.x, point.y) == (3, -2)


def test_is_origin_only_for_zero_point():
    assert Point(0, 0).is_origin()
    assert not Point(0, 1).is_origin()
