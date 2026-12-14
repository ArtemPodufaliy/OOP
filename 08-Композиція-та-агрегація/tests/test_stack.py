import pytest

from project.task_8_6.stack import Stack


def test_push_and_pop():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert stack.pop() == 2
    assert stack.peek() == 1
    assert stack.size() == 1


@pytest.mark.parametrize("method", ["append", "insert", "sort"])
def test_has_no_list_methods(method):
    assert not hasattr(Stack(), method)


def test_pop_empty_fails():
    with pytest.raises(IndexError):
        Stack().pop()
