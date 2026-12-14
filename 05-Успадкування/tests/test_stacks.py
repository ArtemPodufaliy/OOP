import pytest

from project.task_5_9.counting_stack import CountingStack
from project.task_5_9.limited_stack import LimitedStack
from project.task_5_9.stack import Stack
from project.task_5_9.stack_overflow_error import StackOverflowError


def test_limited_stack_overflow():
    stack = LimitedStack(1)
    stack.push(1)

    with pytest.raises(StackOverflowError):
        stack.push(2)


def test_counting_stack():
    stack = CountingStack()
    stack.push(1)
    stack.push(2)
    stack.pop()

    assert stack.push_count == 2


def test_limited_stack_is_stack():
    assert isinstance(LimitedStack(1), Stack)


def test_pop_empty_fails():
    with pytest.raises(IndexError):
        Stack().pop()
