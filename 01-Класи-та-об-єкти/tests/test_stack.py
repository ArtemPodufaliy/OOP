from project.stack import Stack


def test_pop_returns_none_when_empty():
    assert Stack().pop() is None


def test_peek_does_not_remove_item():
    stack = Stack()
    stack.push(1)

    assert stack.peek() == 1
    assert stack.size() == 1


def test_pop_returns_last_pushed_item():
    stack = Stack()
    stack.push(1)
    stack.push(2)

    assert stack.pop() == 2
    assert not stack.is_empty()
