import pytest

from project.task_12_6.adult import Adult
from project.task_12_6.child import Child
from project.task_12_6.group import Group
from project.task_12_6.senior import Senior
from project.task_12_6.total import total


@pytest.mark.parametrize("ticket, expected", [
    (Adult(), 100), (Child(), 50), (Senior(), 70),
])
def test_price(ticket, expected):
    assert ticket.price(100) == expected


def test_total():
    assert total([Adult(), Child()], 100) == 150


def test_group_works_with_total():
    assert total([Group(10)], 100) == 900


def test_incorrect_group_fails():
    with pytest.raises(ValueError):
        Group(0)
